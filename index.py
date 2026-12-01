<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CampusConnect Portal</title>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
  <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Plus Jakarta Sans', sans-serif; }
    body { background-color: #f1f5f9; color: #0f172a; }

    #login-screen {
      min-height: 100vh;
      background: linear-gradient(135deg, #0f172a, #1e3a8a);
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }
    .login-card {
      background: #ffffff;
      width: 100%;
      max-width: 400px;
      padding: 28px;
      border-radius: 16px;
      box-shadow: 0 20px 25px rgba(0,0,0,0.3);
      text-align: center;
    }
    .role-switch {
      display: flex;
      background: #f1f5f9;
      padding: 4px;
      border-radius: 10px;
      margin-bottom: 16px;
    }
    .role-btn {
      flex: 1; padding: 8px; border: none; background: transparent;
      font-size: 13px; font-weight: 700; color: #64748b; border-radius: 8px; cursor: pointer;
    }
    .role-btn.active { background: #ffffff; color: #1e3a8a; box-shadow: 0 2px 4px rgba(0,0,0,0.08); }
    .form-group { text-align: left; margin-bottom: 12px; }
    .form-group label { display: block; font-size: 12px; font-weight: 700; margin-bottom: 4px; color: #334155; }
    .form-group input, .form-group select, .form-group textarea {
      width: 100%; padding: 10px; border: 1.5px solid #cbd5e1; border-radius: 8px; font-size: 13px; outline: none;
    }
    .btn-primary { width: 100%; background: #2563eb; color: #fff; border: none; padding: 11px; border-radius: 8px; font-size: 14px; font-weight: 700; cursor: pointer; margin-top: 6px; }
    .btn-primary:hover { background: #1d4ed8; }

    #dashboard-screen { display: none; min-height: 100vh; }
    header { background: #1e3a8a; color: #fff; padding: 12px 20px; }
    .top-bar { max-width: 900px; margin: 0 auto; display: flex; justify-content: space-between; align-items: center; }
    .btn-sm { background: rgba(255,255,255,0.2); color: #fff; border: none; padding: 6px 12px; border-radius: 6px; font-size: 12px; font-weight: 600; cursor: pointer; }
    nav.tabs { max-width: 900px; margin: 10px auto 0; display: flex; gap: 6px; overflow-x: auto; }
    .tab-btn { background: transparent; color: #cbd5e1; border: none; padding: 6px 12px; border-radius: 6px; font-size: 13px; font-weight: 600; cursor: pointer; white-space: nowrap; }
    .tab-btn.active { background: #2563eb; color: #fff; }

    main { max-width: 900px; margin: 20px auto; padding: 0 15px 40px; }
    .banner { background: linear-gradient(135deg, #1e3a8a, #2563eb); color: #fff; padding: 18px; border-radius: 12px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
    .panel { background: #fff; padding: 18px; border-radius: 12px; border: 1px solid #e2e8f0; margin-bottom: 14px; }
    .panel h3 { font-size: 15px; font-weight: 700; margin-bottom: 12px; color: #1e3a8a; }
    .list-item { padding: 10px 0; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; font-size: 13px; }
    .list-item:last-child { border-bottom: none; }
    .download-btn { background: #2563eb; color: #fff; border: none; padding: 6px 10px; border-radius: 6px; font-size: 11px; font-weight: 700; cursor: pointer; }
    .delete-btn { background: #fee2e2; color: #dc2626; border: none; padding: 4px 8px; border-radius: 4px; font-size: 11px; font-weight: 700; cursor: pointer; }
    .tab-content { display: none; }
    .tab-content.active { display: block; }
  </style>
</head>
<body>

  <!-- LOGIN SCREEN -->
  <section id="login-screen">
    <div class="login-card">
      <div style="width:48px; height:48px; background:#2563eb; color:#fff; font-weight:800; font-size:18px; border-radius:10px; display:inline-flex; align-items:center; justify-content:center; margin-bottom:10px;">CC</div>
      <h2 style="font-size:20px; font-weight:800; margin-bottom:4px;">CampusConnect</h2>
      <p style="font-size:12px; color:#64748b; margin-bottom:16px;">Student Portal & Admin Login</p>

      <div class="role-switch">
        <button type="button" class="role-btn active" id="btn-st" onclick="switchRole('student')">Student Login</button>
        <button type="button" class="role-btn" id="btn-ad" onclick="switchRole('admin')">Admin Login</button>
      </div>

      <!-- STUDENT FORM -->
      <form id="form-student">
        <div class="form-group"><label>Full Name</label><input type="text" id="s-name" placeholder="Enter name" required /></div>
        <div class="form-group"><label>Student Roll No. / ID</label><input type="text" id="s-id" placeholder="Enter Roll No." required /></div>
        <div class="form-group">
          <label>Course</label>
          <select id="s-course">
            <option value="B.Sc. Computer Science">B.Sc. Computer Science</option>
            <option value="BCA">BCA (Computer Applications)</option>
            <option value="B.Tech CS">B.Tech Computer Science</option>
          </select>
        </div>
        <button type="submit" class="btn-primary">Login to Dashboard</button>
      </form>

      <!-- ADMIN FORM -->
      <form id="form-admin" style="display:none;">
        <div class="form-group"><label>Admin ID</label><input type="text" id="a-id" placeholder="Enter Admin ID" required /></div>
        <div class="form-group"><label>Password</label><input type="password" id="a-pass" placeholder="Enter Password" required /></div>
        <button type="submit" class="btn-primary">Login as Admin</button>
      </form>

      <div style="margin-top:14px; border-top:1px solid #e2e8f0; padding-top:10px;">
        <button type="button" onclick="resetApp()" style="background:none; border:none; color:#dc2626; font-size:11px; font-weight:600; cursor:pointer;">🔄 Reset Portal Cache</button>
      </div>
    </div>
  </section>

  <!-- DASHBOARD SCREEN -->
  <section id="dashboard-screen">
    <header>
      <div class="top-bar">
        <strong style="font-size:16px;">🎓 CampusConnect</strong>
        <div style="display:flex; gap:6px;">
          <button class="btn-sm" id="wa-btn" style="background:#16a34a; display:none;" onclick="sendWhatsApp()">💬 Send to WhatsApp</button>
          <button class="btn-sm" id="logout-btn">Logout</button>
        </div>
      </div>
      <nav class="tabs">
        <button class="tab-btn active" data-tab="overview">Overview</button>
        <button class="tab-btn" data-tab="materials">Study Material (PDF)</button>
        <button class="tab-btn" data-tab="notices">Notices</button>
        <button class="tab-btn" data-tab="admin" id="nav-admin" style="display:none; background:#dc2626;">⚙️ Admin Control</button>
      </nav>
    </header>

    <main>
      <div class="banner">
        <div>
          <h3 id="d-name" style="font-size:18px; font-weight:700;">Welcome</h3>
          <p id="d-course" style="font-size:12px; opacity:0.9;">Course</p>
        </div>
        <div style="background:rgba(255,255,255,0.2); padding:5px 12px; border-radius:15px; font-size:12px; font-weight:700;" id="d-id">ID</div>
      </div>

      <!-- OVERVIEW -->
      <div id="tab-overview" class="tab-content active">
        <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap:10px; margin-bottom:14px;">
          <div class="panel" style="margin:0; text-align:center;">
            <span style="font-size:11px; color:#64748b; font-weight:600;">Attendance</span>
            <strong id="st-att" style="font-size:20px; color:#2563eb;">85%</strong>
          </div>
          <div class="panel" style="margin:0; text-align:center;">
            <span style="font-size:11px; color:#64748b; font-weight:600;">CGPA</span>
            <strong id="st-cgpa" style="font-size:20px; color:#2563eb;">8.5</strong>
          </div>
          <div class="panel" style="margin:0; text-align:center;">
            <span style="font-size:11px; color:#64748b; font-weight:600;">Fee Status</span>
            <strong id="st-fee" style="font-size:18px; color:#16a34a;">Cleared</strong>
          </div>
        </div>
        <div class="panel">
          <h3>Recent Notices</h3>
          <div id="home-notices"></div>
        </div>
      </div>

      <!-- MATERIALS -->
      <div id="tab-materials" class="tab-content">
        <div class="panel">
          <h3>Study Notes & PDFs</h3>
          <div id="mat-list"></div>
        </div>
      </div>

      <!-- NOTICES -->
      <div id="tab-notices" class="tab-content">
        <div class="panel">
          <h3>All College Notices</h3>
          <div id="all-notices"></div>
        </div>
      </div>

      <!-- ADMIN PANEL -->
      <div id="tab-admin" class="tab-content">
        <div style="display:grid; grid-template-columns: 1fr; gap:14px;">
          
          <div class="panel">
            <h3>👨‍🎓 Add / Edit Student Record</h3>
            <form id="admin-add-stu">
              <div class="form-group"><label>Roll No. / ID</label><input type="text" id="ast-id" placeholder="e.g. 101" required /></div>
              <div class="form-group"><label>Full Name</label><input type="text" id="ast-name" placeholder="Student Name" required /></div>
              <div class="form-group"><label>Attendance</label><input type="text" id="ast-att" placeholder="e.g. 88%" required /></div>
              <div class="form-group"><label>CGPA</label><input type="text" id="ast-cgpa" placeholder="e.g. 8.9" required /></div>
              <div class="form-group"><label>Fee Status</label><select id="ast-fee"><option value="Cleared">Cleared</option><option value="Pending">Pending</option></select></div>
              <button type="submit" class="btn-primary">Save Student</button>
            </form>
          </div>

          <div class="panel">
            <h3>📋 Registered Students Directory</h3>
            <div id="admin-students-list" style="max-height:220px; overflow-y:auto;"></div>
          </div>

          <div class="panel">
            <h3>📄 Add Study Material (PDF)</h3>
            <form id="admin-add-mat">
              <div class="form-group"><label>Title</label><input type="text" id="m-title" placeholder="Notes Title" required /></div>
              <div class="form-group"><label>Content / Notes</label><textarea id="m-desc" rows="2" placeholder="Write notes content..." required></textarea></div>
              <button type="submit" class="btn-primary">Publish PDF</button>
            </form>
          </div>

          <div class="panel">
            <h3>📢 Publish Notice</h3>
            <form id="admin-add-notice">
              <div class="form-group"><label>Title</label><input type="text" id="an-title" placeholder="Notice Title" required /></div>
              <div class="form-group"><label>Details</label><textarea id="an-desc" rows="2" placeholder="Notice details..." required></textarea></div>
              <button type="submit" class="btn-primary">Post Notice</button>
            </form>
          </div>

        </div>
      </div>
    </main>
  </section>

  <script>
    const dbKey = "cc_ultra_v13";
    const sessionKey = "cc_session_v13";

    // Auto-clean old corrupted localStorage keys on startup
    (function() {
      try {
        for (let i = 0; i < localStorage.length; i++) {
          let k = localStorage.key(i);
          if (k && k.startsWith("cc_") && k !== dbKey && k !== sessionKey) {
            localStorage.removeItem(k);
          }
        }
      } catch(e) {}
    })();

    const defaultDB = {
      students: {
        "251347000009": { name: "Richa", course: "B.Sc. Computer Science", attendance: "86.5%", cgpa: "8.80", fee: "Cleared" }
      },
      notices: [
        { id: 1, date: "02 Dec 2026", title: "Practical lab submissions open till 12th Dec.", desc: "Submit all lab files on time." }
      ],
      materials: [
        { id: 1, title: "Data Structures Lab Manual", content: "Stack, Queue, Linked List notes." },
        { id: 2, title: "Web Technology Notes", content: "HTML, CSS, JavaScript complete guide." }
      ]
    };

    function getDB() {
      try {
        let d = localStorage.getItem(dbKey);
        if (!d) {
          localStorage.setItem(dbKey, JSON.stringify(defaultDB));
          return defaultDB;
        }
        return JSON.parse(d);
      } catch (e) {
        return defaultDB;
      }
    }
    function saveDB(db) { 
      try { localStorage.setItem(dbKey, JSON.stringify(db)); } catch(e){} 
    }

    function switchRole(role) {
      document.getElementById('btn-st').classList.toggle('active', role === 'student');
      document.getElementById('btn-ad').classList.toggle('active', role === 'admin');
      document.getElementById('form-student').style.display = role === 'student' ? 'block' : 'none';
      document.getElementById('form-admin').style.display = role === 'admin' ? 'block' : 'none';
    }

    function resetApp() {
      if(confirm("Reset portal cache?")) {
        localStorage.clear();
        location.reload();
      }
    }

    function downloadPDF(title, content) {
      const { jsPDF } = window.jspdf;
      const doc = new jsPDF();
      doc.setFillColor(30, 58, 138);
      doc.rect(0, 0, 210, 25, 'F');
      doc.setTextColor(255, 255, 255);
      doc.setFontSize(16);
      doc.text("CampusConnect Portal", 15, 16);

      doc.setTextColor(15, 23, 42);
      doc.setFontSize(14);
      doc.text(title, 15, 40);

      doc.setFontSize(11);
      doc.setTextColor(60, 60, 60);
      const split = doc.splitTextToSize(content, 180);
      doc.text(split, 15, 50);
      doc.save(title.replace(/[^a-z0-9]/gi, '_') + ".pdf");
    }

    function sendWhatsApp() {
      let s = JSON.parse(localStorage.getItem(sessionKey));
      if(s && s.role === 'student') {
        let msg = `New Student Registration:\nName: ${s.name}\nRoll No: ${s.id}\nCourse: ${s.course}`;
        window.open(`https://api.whatsapp.com/send?phone=916398655543&text=${encodeURIComponent(msg)}`, '_blank');
      }
    }

    function renderUI(isAdmin) {
      const db = getDB();
      document.getElementById('wa-btn').style.display = isAdmin ? 'none' : 'inline-block';

      let nHtml = "";
      if(db.notices) {
        db.notices.forEach(n => {
          let del = isAdmin ? `<button class="delete-btn" onclick="delNotice(${n.id})">Delete</button>` : '';
          nHtml += `<div class="list-item"><div><small>${n.date}</small><strong>${n.title}</strong></div><div style="display:flex;gap:4px;"><button class="download-btn" onclick="downloadPDF('${n.title}', '${n.desc}')">PDF</button>${del}</div></div>`;
        });
      }
      document.getElementById('home-notices').innerHTML = nHtml || "No notices.";
      document.getElementById('all-notices').innerHTML = nHtml || "No notices.";

      let mHtml = "";
      if(db.materials) {
        db.materials.forEach(m => {
          let del = isAdmin ? `<button class="delete-btn" onclick="delMat(${m.id})">Delete</button>` : '';
          mHtml += `<div class="list-item"><div><strong>${m.title}</strong></div><div style="display:flex;gap:4px;"><button class="download-btn" onclick="downloadPDF('${m.title}', '${m.content}')">PDF</button>${del}</div></div>`;
        });
      }
      document.getElementById('mat-list').innerHTML = mHtml || "No materials.";

      if(isAdmin && db.students) {
        let sHtml = "";
        Object.keys(db.students).forEach(id => {
          let st = db.students[id];
          sHtml += `<div class="list-item"><div><strong>${st.name}</strong> <small>(${id}) | Att: ${st.attendance} | CGPA: ${st.cgpa}</small></div><button class="delete-btn" onclick="delStu('${id}')">Remove</button></div>`;
        });
        document.getElementById('admin-students-list').innerHTML = sHtml || "No students added.";
      }
    }

    function startApp(session) {
      const db = getDB();
      document.getElementById('login-screen').style.display = 'none';
      document.getElementById('dashboard-screen').style.display = 'block';

      if(session.role === 'admin') {
        document.getElementById('d-name').textContent = "Suraj Sanwal (Admin)";
        document.getElementById('d-course').textContent = "Faculty Panel";
        document.getElementById('d-id').textContent = "ADMIN";
        document.getElementById('nav-admin').style.display = 'inline-block';
        renderUI(true);
        switchTab('admin');
      } else {
        document.getElementById('nav-admin').style.display = 'none';
        if(!db.students) db.students = {};
        let stu = db.students[session.id];
        if(!stu) {
          stu = { name: session.name, course: session.course, attendance: "84%", cgpa: "8.5", fee: "Cleared" };
          db.students[session.id] = stu;
          saveDB(db);
        }
        document.getElementById('d-name').textContent = `Welcome, ${stu.name}`;
        document.getElementById('d-course').textContent = stu.course;
        document.getElementById('d-id').textContent = `ID: ${session.id}`;
        document.getElementById('st-att').textContent = stu.attendance;
        document.getElementById('st-cgpa').textContent = stu.cgpa;
        document.getElementById('st-fee').textContent = stu.fee;
        renderUI(false);
        switchTab('overview');
      }
    }

    document.getElementById('form-student').addEventListener('submit', (e) => {
      e.preventDefault();
      const session = {
        role: 'student',
        name: document.getElementById('s-name').value.trim(),
        id: document.getElementById('s-id').value.trim(),
        course: document.getElementById('s-course').value
      };
      localStorage.setItem(sessionKey, JSON.stringify(session));
      startApp(session);
    });

    document.getElementById('form-admin').addEventListener('submit', (e) => {
      e.preventDefault();
      const idInput = document.getElementById('a-id').value.trim();
      const passInput = document.getElementById('a-pass').value.trim();

      if(idInput === 'surajsanwal' && passInput === '6398655543') {
        const session = { role: 'admin' };
        localStorage.setItem(sessionKey, JSON.stringify(session));
        startApp(session);
      } else {
        alert("Wrong Admin ID or Password! Use ID: surajsanwal & Password: 6398655543");
      }
    });

    document.getElementById('admin-add-stu').addEventListener('submit', (e) => {
      e.preventDefault();
      const db = getDB();
      const id = document.getElementById('ast-id').value.trim();
      if(!db.students) db.students = {};
      db.students[id] = {
        name: document.getElementById('ast-name').value.trim(),
        course: "B.Sc. Computer Science",
        attendance: document.getElementById('ast-att').value.trim(),
        cgpa: document.getElementById('ast-cgpa').value.trim(),
        fee: document.getElementById('ast-fee').value
      };
      saveDB(db);
      renderUI(true);
      e.target.reset();
      alert("✅ Student saved!");
    });

    document.getElementById('admin-add-mat').addEventListener('submit', (e) => {
      e.preventDefault();
      const db = getDB();
      if(!db.materials) db.materials = [];
      db.materials.unshift({
        id: Date.now(),
        title: document.getElementById('m-title').value.trim(),
        content: document.getElementById('m-desc').value.trim()
      });
      saveDB(db);
      renderUI(true);
      e.target.reset();
      alert("✅ PDF material added!");
    });

    document.getElementById('admin-add-notice').addEventListener('submit', (e) => {
      e.preventDefault();
      const db = getDB();
      if(!db.notices) db.notices = [];
      db.notices.unshift({
        id: Date.now(),
        date: ne
