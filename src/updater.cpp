// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
#include "updater.h"
#include "cy3d_process.hpp"
#include <rapidjson/document.h>
#include <fstream>
#include <sstream>
#include <cstdlib>
#ifdef _WIN32
#include <shellapi.h>
#endif
namespace cy {
namespace {
constexpr auto releasePage = "https://github.com/MrMybal/Cy3DView/releases";
std::string text(const rapidjson::Value& value, const char* key) {
    return value.HasMember(key) && value[key].IsString() ? value[key].GetString() : "";
}
bool flag(const rapidjson::Value& value, const char* key) {
    return value.HasMember(key) && value[key].IsBool() && value[key].GetBool();
}
std::string readOutput(const std::filesystem::path& path) {
    if (std::filesystem::file_size(path) > 2 * 1024 * 1024)
        throw std::runtime_error("CyInstaller output is too large.");
    std::ifstream input(path, std::ios::binary);
    if (!input)
        throw std::runtime_error("Could not read CyInstaller output.");
    return {std::istreambuf_iterator<char>(input), {}};
}
struct TemporaryLog {
    std::filesystem::path path;
    TemporaryLog() {
#ifdef _WIN32
        wchar_t name[MAX_PATH];
        const auto folder = std::filesystem::temp_directory_path();
        if (!GetTempFileNameW(folder.c_str(), L"CyU", 0, name))
            throw std::runtime_error("Could not create CyInstaller output file.");
        path = name;
#else
        auto name = (std::filesystem::temp_directory_path() / "cy3d-update-XXXXXX").string();
        int fd = mkstemp(name.data());
        if (fd < 0)
            throw std::runtime_error("Could not create CyInstaller output file.");
        close(fd);
        path = name;
#endif
    }
    ~TemporaryLog() {
        std::error_code ec;
        std::filesystem::remove(path, ec);
    }
};
} // namespace
std::filesystem::path applicationSettingsPath(const std::filesystem::path& root) {
#ifdef __linux__
    // Native Debian installations are machine-owned. Existing .run and portable
    // layouts keep their original preference file beside the executable.
    if (std::filesystem::is_regular_file(root / "_cyinstall/deb-install.json")) {
        if (const auto config = std::getenv("XDG_CONFIG_HOME"); config && *config &&
            std::filesystem::path(config).is_absolute())
            return std::filesystem::path(config) / "Cy3DView/Cy3DView.ini";
        if (const auto home = std::getenv("HOME"); home && *home)
            return std::filesystem::path(home) / ".config/Cy3DView/Cy3DView.ini";
    }
#endif
    return root / "Cy3DView.ini";
}
UpdateSnapshot parseInstallerResult(int exitCode, std::string_view output, std::string_view operation) {
    UpdateSnapshot result;
    result.phase = UpdatePhase::Failed;
    rapidjson::Document final;
    std::istringstream lines{std::string(output)};
    std::string line;
    bool found = false;
    while (std::getline(lines, line)) {
        rapidjson::Document event;
        event.Parse(line.data(), line.size());
        if (!event.HasParseError() && event.IsObject() && text(event, "type") == "result") {
            final.Swap(event);
            found = true;
        }
    }
    if (!found || !final.HasMember("v") || !final["v"].IsInt() || final["v"].GetInt() != 1 ||
        !final.HasMember("code") || !final["code"].IsInt() || final["code"].GetInt() != exitCode)
        throw std::runtime_error("Invalid CyInstaller response.");
    if (final.HasMember("app_id") && text(final, "app_id") != installerAppId)
        throw std::runtime_error("CyInstaller application identity mismatch.");
    result.version = text(final, "latest_version");
    result.offline = flag(final, "offline");
    result.cached = flag(final, "cached");
    result.mandatory = flag(final, "mandatory");
    if (final.HasMember("changelog") && final["changelog"].IsArray())
        for (const auto& entry : final["changelog"].GetArray())
            if (entry.IsObject())
                result.notes += text(entry, "version") + "\n" + text(entry, "notes") + "\n";
    if (operation == "startup" && exitCode == 103)
        result.phase = UpdatePhase::RollbackRequired;
    else if (exitCode == 0) {
        if (text(final, "status") == "error")
            throw std::runtime_error("Invalid CyInstaller success status.");
        result.phase = operation == "startup"   ? UpdatePhase::AwaitingConfirmation
                       : operation == "confirm" ? UpdatePhase::Idle
                                                : UpdatePhase::Current;
    } else if (operation == "check" && (exitCode == 100 || exitCode == 102)) {
        if (result.version.empty())
            throw std::runtime_error("CyInstaller omitted the available version.");
        result.phase = exitCode == 100 ? UpdatePhase::Available : UpdatePhase::Ready;
    } else {
        result.error = text(final, "message");
        if (result.error.empty())
            result.error = text(final, "error");
        if (result.error.empty())
            result.error = "CyInstaller exit " + std::to_string(exitCode) + ": " + text(final, "status");
    }
    return result;
}
Updater::Updater(std::filesystem::path root, std::function<void()> wake)
    : root_(std::filesystem::absolute(std::move(root)).lexically_normal()), wake_(std::move(wake)) {
#ifdef _WIN32
    cli_ = root_ / "_cyinstall/cyinstall.exe";
    ui_ = root_ / "_cyinstall/cyinstall-ui.exe";
#else
    cli_ = root_ / "_cyinstall/cyinstall";
    ui_ = root_ / "_cyinstall/cyinstall-ui";
#endif
    try {
        if (!std::filesystem::exists(root_ / "_cyinstall"))
            return;
        state_.phase = UpdatePhase::NeedsRepair;
        state_.error = "CyInstaller installation needs repair. Use the official offline setup.";
        if (!std::filesystem::is_regular_file(cli_) || !std::filesystem::is_regular_file(ui_))
            return;
        rapidjson::Document receipt;
        const auto json = readOutput(root_ / "_cyinstall/app-install.json");
        receipt.Parse(json.data(), json.size());
        if (receipt.HasParseError() || !receipt.IsObject() || text(receipt, "app_id") != installerAppId ||
            text(receipt, "install_dir").empty())
            return;
        const auto withinRoot = [this](const std::filesystem::path& candidate) {
            const auto relative = std::filesystem::weakly_canonical(candidate).lexically_relative(
                std::filesystem::weakly_canonical(root_));
            return !relative.empty() && !relative.is_absolute() && *relative.begin() != "..";
        };
        if (!withinRoot(cli_) || !withinRoot(ui_))
            return;
        const bool portable = flag(receipt, "portable");
        const auto markerFile = root_ / "_cyinstall/portable.json";
        if (portable) {
            rapidjson::Document marker;
            const auto markerJson = readOutput(markerFile);
            marker.Parse(markerJson.data(), markerJson.size());
            if (marker.HasParseError() || !marker.IsObject() ||
                text(marker, "app_id") != installerAppId || !marker.HasMember("portable_format") ||
                !marker["portable_format"].IsInt() || marker["portable_format"].GetInt() != 1 ||
                text(receipt, "install_dir") != ".")
                return;
            if (receipt.HasMember("paths") && receipt["paths"].IsObject())
                for (auto field = receipt["paths"].MemberBegin();
                     field != receipt["paths"].MemberEnd(); ++field) {
                    if (!field->value.IsString())
                        continue;
                    const auto path = std::filesystem::u8path(field->value.GetString());
                    if (path.is_absolute() || !withinRoot(root_ / path))
                        return;
                }
        } else if (std::filesystem::exists(markerFile)) {
            return;
        }
        const auto recorded = portable ? root_ :
            std::filesystem::weakly_canonical(std::filesystem::u8path(text(receipt, "install_dir")));
        if (!std::filesystem::equivalent(recorded, root_))
            return;
        managed_ = true;
        state_.phase = UpdatePhase::Idle;
        state_.error.clear();
    } catch (...) {
        state_.phase = UpdatePhase::NeedsRepair;
        state_.error = "CyInstaller installation needs repair. Use the official offline setup.";
    }
}
Updater::~Updater() {
    // Preserve startup accounting even if graphics initialization failed immediately.
    if (snapshot().phase == UpdatePhase::Checking)
        cancel_ = true;
    if (worker_.joinable())
        worker_.join();
#ifdef _WIN32
    if (ui_process_)
        CloseHandle(static_cast<HANDLE>(ui_process_));
#else
    if (ui_pid_ > 0)
        waitpid(ui_pid_, nullptr, WNOHANG);
#endif
}
UpdateSnapshot Updater::snapshot() const {
    std::lock_guard lock(mutex_);
    return state_;
}
void Updater::publish(UpdateSnapshot state) {
    {
        std::lock_guard lock(mutex_);
        state_ = std::move(state);
    }
    if (wake_)
        wake_();
}
bool Updater::busy() const {
#ifdef _WIN32
    if (ui_process_ && WaitForSingleObject(static_cast<HANDLE>(ui_process_), 0) == WAIT_TIMEOUT)
        return true;
#else
    if (ui_pid_ > 0 && waitpid(ui_pid_, nullptr, WNOHANG) == 0)
        return true;
#endif
    const auto phase = snapshot().phase;
    return phase == UpdatePhase::Starting || phase == UpdatePhase::Confirming ||
           phase == UpdatePhase::Checking;
}
void Updater::command(const char* operation, UpdatePhase phase, bool automatic) {
    if (!managed_ || busy())
        return;
    if (worker_.joinable())
        worker_.join();
    cancel_ = false;
    UpdateSnapshot initial;
    initial.phase = phase;
    publish(initial);
    worker_ = std::jthread([this, operation = std::string(operation), automatic] {
        try {
            TemporaryLog log;
            Cy3DHost host{};
            host.context = &cancel_;
            host.is_cancelled = [](void* p) { return static_cast<std::atomic<bool>*>(p)->load() ? 1 : 0; };
            std::vector<std::string> args{"--json", operation};
            if (automatic)
                args.push_back("--auto");
            const auto code = cy::run(cli_, args, log.path, &host, 75);
            publish(parseInstallerResult(code, readOutput(log.path), operation));
        } catch (const std::exception& error) {
            UpdateSnapshot result;
            result.phase = cancel_ ? UpdatePhase::Cancelled : UpdatePhase::Failed;
            if (!cancel_)
                result.error = error.what();
            publish(std::move(result));
        }
    });
}
void Updater::startup() {
    if (started_)
        return;
    started_ = true;
    command("startup", UpdatePhase::Starting);
}
void Updater::confirmHealthy() {
    if (snapshot().phase == UpdatePhase::AwaitingConfirmation)
        command("confirm", UpdatePhase::Confirming);
}
void Updater::check(bool automatic) {
    if (!started_ || snapshot().phase == UpdatePhase::AwaitingConfirmation ||
        snapshot().phase == UpdatePhase::RollbackRequired)
        return;
    command("check", UpdatePhase::Checking, automatic);
}
bool Updater::launchWindow(bool rollback, bool french, std::string& error) {
    error.clear();
    if (!managed_ || busy()) {
        error = "CyInstaller is unavailable or busy.";
        return false;
    }
    std::vector<std::string> args{rollback ? "startup" : "update"};
    if (!rollback)
        args.push_back("ui");
    args.insert(args.end(), {"--lang", french ? "fr" : "en", "--wait-pid"});
#ifdef _WIN32
    args.push_back(std::to_string(GetCurrentProcessId()));
#else
    args.push_back(std::to_string(getpid()));
#endif
    args.push_back("--relaunch");
#ifdef _WIN32
    if (ui_process_) {
        if (WaitForSingleObject(static_cast<HANDLE>(ui_process_), 0) == WAIT_TIMEOUT)
            return true;
        CloseHandle(static_cast<HANDLE>(ui_process_));
        ui_process_ = nullptr;
    }
    std::wstring command = quote(ui_.wstring());
    for (const auto& arg : args)
        command += L" " + quote(wide(arg));
    STARTUPINFOW start{sizeof(start)};
    PROCESS_INFORMATION process{};
    const DWORD flags = CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP | CREATE_BREAKAWAY_FROM_JOB;
    bool launched = CreateProcessW(ui_.c_str(), command.data(), nullptr, nullptr, FALSE, flags, nullptr,
                                   ui_.parent_path().c_str(), &start, &process) != 0;
    if (!launched)
        launched = CreateProcessW(ui_.c_str(), command.data(), nullptr, nullptr, FALSE,
                                  flags & ~CREATE_BREAKAWAY_FROM_JOB, nullptr, ui_.parent_path().c_str(),
                                  &start, &process) != 0;
    if (launched) {
        CloseHandle(process.hThread);
        ui_process_ = process.hProcess;
        return true;
    }
#else
    if (ui_pid_ > 0 && waitpid(ui_pid_, nullptr, WNOHANG) == 0)
        return true;
    std::vector<std::string> storage{pathText(ui_)};
    storage.insert(storage.end(), args.begin(), args.end());
    std::vector<char*> argv;
    for (auto& value : storage)
        argv.push_back(value.data());
    argv.push_back(nullptr);
    posix_spawnattr_t attrs;
    posix_spawnattr_init(&attrs);
    posix_spawnattr_setflags(&attrs, POSIX_SPAWN_SETPGROUP);
    posix_spawnattr_setpgroup(&attrs, 0);
    pid_t pid;
    int code = posix_spawn(&pid, storage[0].c_str(), nullptr, &attrs, argv.data(), environ);
    posix_spawnattr_destroy(&attrs);
    if (!code) {
        ui_pid_ = pid;
        return true;
    }
#endif
    error = "Could not open the installed CyInstaller window.";
    return false;
}
bool Updater::openReleases() {
#ifdef _WIN32
    return reinterpret_cast<INT_PTR>(ShellExecuteW(nullptr, L"open", wide(releasePage).c_str(), nullptr,
                                                   nullptr, SW_SHOWNORMAL)) > 32;
#else
#ifdef __APPLE__
    const char* command = "/usr/bin/open";
#else
    const char* command = "xdg-open";
#endif
    char* args[]{const_cast<char*>(command), const_cast<char*>(releasePage), nullptr};
    pid_t pid;
    if (posix_spawnp(&pid, command, nullptr, nullptr, args, environ))
        return false;
    std::thread([pid] { waitpid(pid, nullptr, 0); }).detach();
    return true;
#endif
}
} // namespace cy
