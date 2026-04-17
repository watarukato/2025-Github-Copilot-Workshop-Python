(async function bootstrap() {
  try {
    await window.pomodoroApi.fetchSettings();
  } catch (error) {
    console.error('設定の取得に失敗しました。', error);
  }
})();
