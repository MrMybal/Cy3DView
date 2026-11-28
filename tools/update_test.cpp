// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
#include "updater.h"
#include <chrono>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <thread>
#ifdef _WIN32
#ifndef NOMINMAX
#define NOMINMAX
#endif
#include <windows.h>
#include <shellapi.h>
#endif
using namespace cy;
void require(bool value, const char* error) {
    if (!value)
        throw std::runtime_error(error);
}
void wait(Updater& updater) {
    const auto deadline = std::chrono::steady_clock::now() + std::chrono::seconds(90);
    while (updater.busy()) {
        require(std::chrono::steady_clock::now() < deadline, "Engine adapter timeout");
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    auto state = updater.snapshot();
    if (state.phase == UpdatePhase::Failed)
        throw std::runtime_error(state.error);
}
std::string event(int code, const char* extra = "") {
    return "{\"v\":1,\"type\":\"result\",\"code\":" + std::to_string(code) +
           ",\"app_id\":\"mrmybal.cy3dview\",\"status\":\"ok\"" + extra + "}\n";
}
int main(int argc, char** argv) {
    try {
        if (argc >= 4 && std::string_view(argv[1]) == "--root") {
            std::filesystem::path installationRoot;
#ifdef _WIN32
            int wideCount = 0;
            auto wideArgs = CommandLineToArgvW(GetCommandLineW(), &wideCount);
            if (!wideArgs || wideCount < 3)
                throw std::runtime_error("Could not read the Unicode installation path");
            installationRoot = wideArgs[2];
            LocalFree(wideArgs);
#else
            installationRoot = std::filesystem::u8path(argv[2]);
#endif
            if (std::string_view(argv[3]) == "settings-path") {
                const auto value = applicationSettingsPath(installationRoot).u8string();
                std::cout.write(reinterpret_cast<const char*>(value.data()), value.size());
                std::cout << '\n';
                return 0;
            }
            Updater updater(installationRoot);
            require(updater.managed(), "Installation not registered or needs repair");
            updater.startup();
            wait(updater);
            if (updater.snapshot().phase == UpdatePhase::RollbackRequired)
                return 103;
            if (std::string_view(argv[3]) == "confirm") {
                updater.confirmHealthy();
                wait(updater);
            }
            if (std::string_view(argv[3]) == "check") {
                updater.confirmHealthy();
                wait(updater);
                updater.check(argc > 4);
                wait(updater);
            }
            auto state = updater.snapshot();
            std::cout << "version=" << state.version << " offline=" << state.offline
                      << " cached=" << state.cached << '\n';
            return state.phase == UpdatePhase::Available ? 100 : state.phase == UpdatePhase::Ready ? 102 : 0;
        }
        require(parseInstallerResult(0, event(0), "startup").phase == UpdatePhase::AwaitingConfirmation,
                "Startup confirmed too early");
        require(parseInstallerResult(103, event(103), "startup").phase == UpdatePhase::RollbackRequired,
                "Rollback request lost");
        require(parseInstallerResult(0, event(0), "confirm").phase == UpdatePhase::Idle,
                "Health confirmation lost");
        auto available = parseInstallerResult(
            100,
            "{\"type\":\"log\",\"message\":\"result noise\"}\n" +
                event(100, ",\"latest_version\":\"0.7.1\",\"mandatory\":true,\"offline\":true,\"changelog\":["
                           "{\"version\":\"0.7.1\",\"notes\":\"Fixes\\nDetails\"}]"),
            "check");
        require(available.phase == UpdatePhase::Available && available.offline && available.mandatory &&
                    available.notes.find("Fixes\nDetails") != std::string::npos,
                "Engine status details lost");
        require(parseInstallerResult(102, event(102, ",\"latest_version\":\"0.7.1\""), "check").phase ==
                    UpdatePhase::Ready,
                "Ready status lost");
        require(parseInstallerResult(5, event(5, ",\"message\":\"offline without cache\""), "check").phase ==
                    UpdatePhase::Failed,
                "Network failure treated as current");
        for (auto output :
             {std::string("{}"), event(0), std::string("{\"v\":2,\"type\":\"result\",\"code\":100}"),
              std::string("{\"v\":1,\"type\":\"result\",\"code\":100,\"app_id\":\"other.app\"}")}) {
            bool rejected = false;
            try {
                parseInstallerResult(100, output, "check");
            } catch (...) {
                rejected = true;
            }
            require(rejected, "Invalid engine response accepted");
        }
        auto root = std::filesystem::temp_directory_path() /
                    ("cy3d-engine-test-" +
                     std::to_string(std::chrono::steady_clock::now().time_since_epoch().count()));
        std::filesystem::create_directories(root);
        {
            Updater unmanaged(root);
            require(!unmanaged.managed() && unmanaged.snapshot().phase == UpdatePhase::Unmanaged,
                    "Portable copy was treated as managed");
        }
        std::filesystem::create_directories(root / "_cyinstall");
        {
            Updater broken(root);
            require(!broken.managed() && broken.snapshot().phase == UpdatePhase::NeedsRepair,
                    "Broken installation used a fallback");
        }
        std::filesystem::remove(root / "_cyinstall");
        std::filesystem::create_directories(root / "_cyinstall");
        const auto write = [&](const char* name, const std::string& content) {
            std::ofstream file(root / "_cyinstall" / name);
            file << content;
        };
#ifdef _WIN32
        write("cyinstall.exe", "fixture");
        write("cyinstall-ui.exe", "fixture");
#else
        write("cyinstall", "fixture");
        write("cyinstall-ui", "fixture");
#endif
        write("portable.json", "{\"portable_format\":1,\"app_id\":\"mrmybal.cy3dview\"}");
        const std::string valid = "{\"app_id\":\"mrmybal.cy3dview\",\"portable\":true,"
            "\"install_dir\":\".\",\"paths\":{\"config\":\"UserData/config\"}}";
        write("app-install.json", valid);
        {
            Updater portable(root);
            require(portable.managed(), "Valid portable receipt rejected");
        }
        const auto moved = root.string() + "-moved";
        std::filesystem::rename(root, moved);
        {
            Updater portable(moved);
            require(portable.managed(), "Moved portable receipt rejected");
        }
        std::filesystem::rename(moved, root);
        write("app-install.json", "{\"app_id\":\"mrmybal.cy3dview\",\"portable\":true,"
            "\"install_dir\":\".\",\"paths\":{\"config\":\"../outside\"}}");
        { Updater escaped(root); require(!escaped.managed(), "Escaping portable path accepted"); }
        write("app-install.json", valid);
        write("portable.json", "{\"portable_format\":1,\"app_id\":\"other.app\"}");
        { Updater other(root); require(!other.managed(), "Another portable identity accepted"); }
        std::filesystem::remove_all(root / "_cyinstall");
        std::filesystem::remove(root);
        std::cout << "CyInstaller protocol, lifecycle and unmanaged-installation contracts passed.\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
