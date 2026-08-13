document.addEventListener('DOMContentLoaded', function(){
  const sidebar = document.getElementById('sidebar');
  const sidebarToggle = document.getElementById('sidebarToggle');
  const mobileMenuToggle = document.getElementById('mobileMenuToggle');
  const modalRoot = document.getElementById('modalRoot');
  const addTaskBtn = document.getElementById('addTaskBtn');
  const addTaskModal = document.getElementById('addTaskModal');
  const editTaskModal = document.getElementById('editTaskModal');
  const searchInput = document.getElementById('searchInput');
  const searchClear = document.getElementById('searchClear');

  // Sidebar mobile toggle
  function toggleSidebar(){
    sidebar.classList.toggle('open');
  }
  if(sidebarToggle) sidebarToggle.addEventListener('click', toggleSidebar);
  if(mobileMenuToggle) mobileMenuToggle.addEventListener('click', toggleSidebar);

  // Modal helpers
  function openModal(el){ el.setAttribute('aria-hidden','false'); document.body.style.overflow='hidden'; }
  function closeModal(el){ el.setAttribute('aria-hidden','true'); document.body.style.overflow='auto'; }
  document.querySelectorAll('.modal-close').forEach(b=>b.addEventListener('click', (e)=>{ closeModal(e.target.closest('.modal')); }));
  // Add task button
  if(addTaskBtn){ addTaskBtn.addEventListener('click', ()=> openModal(addTaskModal)); }
  document.querySelectorAll('#emptyAdd').forEach(b=>b.addEventListener('click', ()=> openModal(addTaskModal)));

  // Close modal when clicking backdrop
  document.querySelectorAll('.modal').forEach(m=> m.addEventListener('click', (e)=>{ if(e.target===m) closeModal(m); }));

  // Compute stats from tasks
  function computeStats(){
    const tasks = Array.from(document.querySelectorAll('#tasksContainer .task-card'));
    const total = tasks.length;
    const completed = tasks.filter(t=>t.dataset.status==='completed').length;
    const pending = tasks.filter(t=>t.dataset.status==='pending').length;
    const high = tasks.filter(t=>t.dataset.priority==='high').length;
    const pct = total?Math.round((completed/total)*100):0;
    document.getElementById('totalCount').textContent = total;
    document.getElementById('completedCount').textContent = completed;
    document.getElementById('pendingCount').textContent = pending;
    document.getElementById('highCount').textContent = high;
    document.getElementById('progressFill').style.width = pct + '%';
    document.getElementById('progressSummary').textContent = `${pct}% completed`;
  }
  computeStats();

  // Filters
  document.querySelectorAll('.filter-btn').forEach(btn=> btn.addEventListener('click', (e)=>{
    document.querySelectorAll('.filter-btn').forEach(b=>b.classList.remove('active'));
    btn.classList.add('active');
    const f = btn.dataset.filter;
    document.querySelectorAll('#tasksContainer .task-card').forEach(card=>{
      if(f==='all') card.style.display = '';
      else if(f==='high') card.style.display = (card.dataset.priority==='high')? '':'none';
      else card.style.display = (card.dataset.status===f)? '':'none';
    });
  }));

  // Search
  function runSearch(){
    const q = (searchInput.value||'').toLowerCase().trim();
    document.querySelectorAll('#tasksContainer .task-card').forEach(card=>{
      const title = (card.dataset.title||'').toLowerCase();
      const desc = (card.dataset.desc||'').toLowerCase();
      card.style.display = (!q || title.includes(q) || desc.includes(q))? '' : 'none';
    });
  }
  if(searchInput){ searchInput.addEventListener('input', runSearch); }
  if(searchClear){ searchClear.addEventListener('click', ()=>{ searchInput.value=''; runSearch(); }); }

  // Edit: fetch the edit page content and show in modal
  document.querySelectorAll('.btn-edit').forEach(btn=> btn.addEventListener('click', async (e)=>{
    // allow normal navigation if JS prevented
    e.preventDefault();
    const url = btn.getAttribute('href');
    try{
      const resp = await fetch(url);
      const html = await resp.text();
      editTaskModal.innerHTML = html;
      openModal(editTaskModal);
      // attach modal close for newly inserted content
      editTaskModal.querySelectorAll('.modal-close').forEach(b=>b.addEventListener('click', ()=> closeModal(editTaskModal)));
    }catch(err){ console.error(err); window.location.href = url; }
  }));

  // Delete confirmation: intercept delete forms
  document.querySelectorAll('.delete-form').forEach(form=>{
    form.addEventListener('submit', function(e){
      e.preventDefault();
      const confirmed = confirm('Delete this task? This action cannot be undone.');
      if(confirmed) form.submit();
    });
  });

  // After any form submit, recompute stats on page load changes by using a small delay to allow server redirect
  const observer = new MutationObserver(()=> computeStats());
  const container = document.getElementById('tasksContainer');
  if(container) observer.observe(container, {childList:true,subtree:true});
});
