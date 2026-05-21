(function () {
  const body = document.body;
  const themeBtn = document.getElementById('themeBtn');
  const savedTheme = localStorage.getItem('taskflow-theme') || 'light';
  const notifiedKey = 'taskflow-notified-reminders';

  body.classList.toggle('dark', savedTheme === 'dark');
  updateThemeIcon();

  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      body.classList.toggle('dark');
      localStorage.setItem('taskflow-theme', body.classList.contains('dark') ? 'dark' : 'light');
      updateThemeIcon();
    });
  }

  function updateThemeIcon() {
    if (!themeBtn) return;
    const icon = themeBtn.querySelector('i');
    if (!icon) return;
    icon.className = body.classList.contains('dark') ? 'fa-solid fa-sun' : 'fa-solid fa-moon';
  }

  function getNotifiedIds() {
    try {
      return JSON.parse(localStorage.getItem(notifiedKey) || '[]');
    } catch (error) {
      return [];
    }
  }

  function setNotifiedIds(ids) {
    localStorage.setItem(notifiedKey, JSON.stringify(ids.slice(-60)));
  }

  async function checkReminders() {
    if (!document.body || !('Notification' in window)) return;

    try {
      const response = await fetch('/api/reminders/');
      if (!response.ok) return;
      const data = await response.json();
      const notified = getNotifiedIds();

      for (const reminder of data.reminders || []) {
        if (notified.includes(reminder.id)) continue;
        await notify(reminder.title);
        notified.push(reminder.id);
      }

      setNotifiedIds(notified);
    } catch (error) {
      console.warn('Reminder check failed', error);
    }
  }

  async function notify(title) {
    if (Notification.permission === 'default') {
      await Notification.requestPermission();
    }

    if (Notification.permission === 'granted') {
      new Notification('TaskFlow reminder', {
        body: title,
        icon: '/static/favicon.ico',
      });
    }
  }

  window.addEventListener('load', function () {
    window.setTimeout(checkReminders, 1500);
    window.setInterval(checkReminders, 60000);
  });
})();
