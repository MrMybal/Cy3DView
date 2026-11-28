// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
#pragma once
#include <atomic>
#include <filesystem>
#include <functional>
#include <mutex>
#include <string>
#include <string_view>
#include <thread>
namespace cy {
inline constexpr auto installerAppId = "mrmybal.cy3dview";
std::filesystem::path applicationSettingsPath(const std::filesystem::path& installationRoot);
enum class UpdatePhase {
    Unmanaged,
    NeedsRepair,
    Idle,
    Starting,
    AwaitingConfirmation,
    Confirming,
    RollbackRequired,
    Checking,
    Current,
    Available,
    Ready,
    Failed,
    Cancelled
};
struct UpdateSnapshot {
    UpdatePhase phase = UpdatePhase::Unmanaged;
    std::string version, notes, error;
    bool offline = false, cached = false, mandatory = false;
};
// Release selection and verification belong to CyInstaller, not this adapter.
UpdateSnapshot parseInstallerResult(int exitCode, std::string_view output, std::string_view operation);
class Updater {
    std::filesystem::path root_, cli_, ui_;
    mutable std::mutex mutex_;
    UpdateSnapshot state_;
    std::atomic<bool> cancel_{false};
    std::jthread worker_;
    std::function<void()> wake_;
    bool managed_ = false, started_ = false;
    void* ui_process_ = nullptr;
    int ui_pid_ = -1;
    void publish(UpdateSnapshot);
    void command(const char*, UpdatePhase, bool automatic = false);
    bool launchWindow(bool rollback, bool french, std::string& error);

  public:
    explicit Updater(std::filesystem::path installationRoot, std::function<void()> wake = {});
    ~Updater();
    bool managed() const { return managed_; }
    bool busy() const;
    UpdateSnapshot snapshot() const;
    void startup();
    void confirmHealthy();
    void check(bool automatic = false);
    void cancel() { cancel_ = true; }
    bool showWindow(bool french, std::string& error) { return launchWindow(false, french, error); }
    bool showRollback(bool french, std::string& error) { return launchWindow(true, french, error); }
    static bool openReleases();
};
} // namespace cy
