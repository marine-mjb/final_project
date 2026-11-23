<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>QCU Student Marketplace — Quezon City University Peer Exchange</title>
  <!-- Tailwind CSS via CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Google Fonts: Inter -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <!-- Lucide Icons via CDN -->
  <script src="https://unpkg.com/lucide@latest"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: {
            sans: ['Inter', 'sans-serif'],
          },
          colors: {
            qcu: {
              blue: '#0B2D6B',
              royal: '#1D4ED8',
              red: '#C8102E',
              crimson: '#DC2626',
              gold: '#FACC15',
              amber: '#EAB308',
            }
          }
        }
      }
    }
  </script>
  <style>
    /* Custom scrollbar & smooth transitions */
    ::-webkit-scrollbar {
      width: 6px;
      height: 6px;
    }
    ::-webkit-scrollbar-track {
      background: #f1f5f9;
    }
    ::-webkit-scrollbar-thumb {
      background: #cbd5e1;
      border-radius: 9999px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: #94a3b8;
    }
    .no-scrollbar::-webkit-scrollbar {
      display: none;
    }
    .no-scrollbar {
      -ms-overflow-style: none;
      scrollbar-width: none;
    }
    @keyframes fadeInScale {
      from {
        opacity: 0;
        transform: scale(0.97) translateY(6px);
      }
      to {
        opacity: 1;
        transform: scale(1) translateY(0);
      }
    }
    .animate-modal {
      animation: fadeInScale 0.2s ease-out forwards;
    }
  </style>
</head>
<body class="bg-slate-50 text-slate-800 font-sans antialiased selection:bg-blue-100 selection:text-qcu-blue">

  <!-- Toast Notification Container -->
  <div id="toast-container" class="fixed bottom-5 right-5 z-50 flex flex-col gap-2 pointer-events-none"></div>

  <!-- Top QCU Campus Announcement Strip (Red & Blue Split Accent with Golden Yellow Pill) -->
  <div class="bg-gradient-to-r from-[#0B2D6B] via-[#133B87] to-[#C8102E] text-white text-xs py-2 px-4 text-center flex flex-wrap items-center justify-center gap-2 border-b border-yellow-400/30">
    <span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-extrabold bg-yellow-400 text-[#0B2D6B] shadow-xs">
      <i data-lucide="shield-check" class="w-3 h-3"></i> QCU VERIFIED
    </span>
    <span class="font-medium">Official peer-to-peer marketplace for Quezon City University students across San Bartolome, San Francisco & Batasan Hills!</span>
  </div>

  <!-- Sticky Header & Navigation -->
  <header class="sticky top-0 z-30 bg-white/95 backdrop-blur-md border-b-2 border-[#0B2D6B]/10 shadow-sm">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex flex-wrap items-center justify-between gap-3 py-3.5">
        
        <!-- Brand Logo (Custom QCU Shield SVG) & Campus Selector -->
        <div class="flex items-center gap-3">
          <button onclick="resetAllFilters()" class="flex items-center gap-2.5 text-left group focus:outline-none">
            <!-- Custom QCU Shield Emblem SVG -->
            <div class="w-11 h-11 rounded-xl bg-gradient-to-br from-[#0B2D6B] to-[#1D4ED8] p-1.5 flex items-center justify-center shadow-md shadow-blue-900/20 border-2 border-yellow-400 group-hover:scale-105 transition-transform shrink-0">
              <svg viewBox="0 0 64 64" class="w-full h-full" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
                <!-- Shield Base -->
                <path d="M32 4L10 13V30C10 45.2 19.4 58.3 32 61C44.6 58.3 54 45.2 54 30V13L32 4Z" fill="#0B2D6B" stroke="#FACC15" stroke-width="3.5"/>
                <!-- Crimson Diagonal Sash -->
                <path d="M12 22L52 38V30L12 14V22Z" fill="#C8102E"/>
                <!-- Open Book & Torch Symbol -->
                <path d="M21 37C24.5 35.5 28.5 36 32 38C35.5 36 39.5 35.5 43 37V46C39.5 44.5 35.5 45 32 47C28.5 45 24.5 44.5 21 46V37Z" fill="#FFFFFF"/>
                <circle cx="32" cy="23" r="5" fill="#FACC15"/>
              </svg>
            </div>
            <div>
              <span class="block text-lg sm:text-xl font-black tracking-tight leading-none">
                <span class="text-[#0B2D6B]">QCU</span> <span class="text-[#C8102E]">Student</span> <span class="text-slate-900">Marketplace</span>
              </span>
              <span class="text-[11px] font-semibold text-slate-500">Quezon City University • Campus Buy, Sell & Services</span>
            </div>
          </button>

          <!-- Header Campus Selector Dropdown -->
          <div class="hidden lg:flex items-center bg-blue-50/80 hover:bg-blue-100/70 transition-colors rounded-xl px-3 py-1.5 border border-blue-200">
            <i data-lucide="map-pin" class="w-3.5 h-3.5 text-[#C8102E] mr-1.5 shrink-0"></i>
            <select id="campus-selector" onchange="handleCampusDropdownChange()" aria-label="Select QCU Campus" class="bg-transparent text-xs font-bold text-[#0B2D6B] focus:outline-none cursor-pointer pr-1">
              <option value="all" selected>All Campuses (QCU Wide)</option>
              <option value="San Bartolome (Main Campus)">San Bartolome (Main Campus)</option>
              <option value="San Francisco">San Francisco Campus</option>
              <option value="Batasan Hills">Batasan Hills Campus</option>
            </select>
          </div>
        </div>

        <!-- Search Bar -->
        <div class="order-3 md:order-2 w-full md:w-auto md:flex-1 max-w-xl">
          <div class="relative">
            <i data-lucide="search" class="w-4 h-4 text-[#0B2D6B]/60 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none"></i>
            <input 
              type="text" 
              id="search-input" 
              oninput="renderListings()"
              placeholder="Search QCU uniforms, calculators, BSIT tutoring, laptop repair, dorm gear..." 
              class="w-full pl-10 pr-10 py-2.5 bg-slate-100 border border-slate-200 focus:border-[#0B2D6B] focus:bg-white rounded-xl text-sm text-slate-800 placeholder-slate-400 focus:outline-none focus:ring-4 focus:ring-blue-600/10 transition-all"
            />
            <button id="clear-search-btn" onclick="clearSearch()" class="hidden absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-[#C8102E] p-1">
              <i data-lucide="x" class="w-4 h-4"></i>
            </button>
          </div>
        </div>

        <!-- Action Controls: Saved & Mine, + Post Listing -->
        <div class="order-2 md:order-3 flex items-center gap-2 sm:gap-2.5">
          <!-- Saved & My Listings Button -->
          <button 
            id="my-hub-btn"
            onclick="toggleSavedHubView()"
            class="relative px-3 py-2 rounded-xl border border-blue-200 bg-blue-50/60 hover:bg-blue-100/70 text-xs sm:text-sm font-bold text-[#0B2D6B] flex items-center gap-1.5 transition-all"
          >
            <i data-lucide="bookmark" class="w-4 h-4 text-[#0B2D6B]"></i>
            <span class="hidden sm:inline">Saved & Mine</span>
            <span id="saved-count-badge" class="inline-flex items-center justify-center px-1.5 py-0.5 text-[11px] font-extrabold rounded-full bg-yellow-400 text-[#0B2D6B]">0</span>
          </button>

          <!-- Prominent QCU Crimson Red + Post Listing Button -->
          <button 
            onclick="openPostModal()"
            class="px-3.5 sm:px-4 py-2.5 rounded-xl bg-[#C8102E] hover:bg-[#A60D26] active:scale-[0.98] text-white text-xs sm:text-sm font-bold flex items-center gap-1.5 shadow-md shadow-red-700/25 border border-red-500/30 transition-all cursor-pointer"
          >
            <i data-lucide="plus-circle" class="w-4 h-4 text-yellow-300"></i>
            <span>Post Listing</span>
          </button>
        </div>

      </div>
    </div>
  </header>

  <!-- Main Content Area -->
  <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
    
    <!-- QCU Hero Banner (Vibrant Royal Blue & Crimson Red Gradient with White & Golden Yellow Accents) -->
    <section id="hero-banner" class="mb-6 rounded-2xl bg-gradient-to-r from-[#0B2D6B] via-[#173F8A] to-[#C8102E] text-white p-5 sm:p-7 shadow-lg relative overflow-hidden border-b-4 border-yellow-400">
      <div class="absolute right-0 top-0 -mt-12 -mr-12 w-72 h-72 bg-yellow-400/10 rounded-full blur-2xl pointer-events-none"></div>
      <div class="absolute left-1/3 bottom-0 -mb-16 w-64 h-64 bg-white/5 rounded-full blur-2xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-5">
        <div class="max-w-2xl">
          <div class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white/15 backdrop-blur-xs text-yellow-300 text-xs font-extrabold mb-3 border border-yellow-300/30">
            <i data-lucide="sparkles" class="w-3.5 h-3.5"></i>
            <span>Quezon City University • 3-Campus Student Exchange</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-black tracking-tight mb-2 text-white">
            Buy, sell & hire fellow <span class="text-yellow-300">QCUians</span> on campus.
          </h1>
          <p class="text-blue-50 text-sm sm:text-base leading-relaxed">
            Discover affordable textbooks, PE uniforms, calculators, and gadgets—or book BSIT capstone tutoring, laptop reformatting, and pubmat design across <strong>San Bartolome</strong>, <strong>San Francisco</strong>, and <strong>Batasan Hills</strong>.
          </p>
        </div>
        <div class="grid grid-cols-3 gap-3 sm:gap-4 shrink-0">
          <div class="bg-white/10 backdrop-blur-xs rounded-xl p-3 sm:p-4 text-center border border-white/20">
            <div id="stat-total" class="text-xl sm:text-2xl font-black text-white">10</div>
            <div class="text-[11px] sm:text-xs text-blue-100 font-semibold">Active Posts</div>
          </div>
          <div class="bg-white/10 backdrop-blur-xs rounded-xl p-3 sm:p-4 text-center border border-white/20">
            <div class="text-xl sm:text-2xl font-black text-yellow-300">3</div>
            <div class="text-[11px] sm:text-xs text-blue-100 font-semibold">QCU Campuses</div>
          </div>
          <div class="bg-white/10 backdrop-blur-xs rounded-xl p-3 sm:p-4 text-center border border-white/20">
            <div class="text-xl sm:text-2xl font-black text-white">0%</div>
            <div class="text-[11px] sm:text-xs text-blue-100 font-semibold">Student Fee</div>
          </div>
        </div>
      </div>
    </section>

    <!-- QCU Campus Quick-Filter Bar (Default: All Campuses) -->
    <section class="mb-5 bg-white p-3.5 rounded-2xl border border-slate-200 shadow-xs flex flex-col md:flex-row md:items-center justify-between gap-3">
      <div class="flex items-center gap-2 text-xs font-extrabold uppercase tracking-wider text-[#0B2D6B] shrink-0">
        <span class="w-2.5 h-2.5 rounded-full bg-[#C8102E]"></span>
        <span>Filter by QCU Campus:</span>
      </div>
      <div class="flex items-center gap-2 overflow-x-auto no-scrollbar pb-0.5 md:pb-0">
        <button 
          onclick="setCampusFilter('all')" 
          id="campus-pill-all"
          class="campus-pill px-3.5 py-1.5 rounded-xl text-xs font-bold transition-all shrink-0 flex items-center gap-1.5 bg-[#0B2D6B] text-white shadow-xs"
        >
          <i data-lucide="globe" class="w-3.5 h-3.5 text-yellow-300"></i>
          <span>All Campuses</span>
        </button>
        <button 
          onclick="setCampusFilter('San Bartolome (Main Campus)')" 
          id="campus-pill-sb"
          class="campus-pill px-3.5 py-1.5 rounded-xl text-xs font-bold transition-all shrink-0 flex items-center gap-1.5 bg-slate-100 text-slate-700 hover:bg-blue-50 hover:text-[#0B2D6B] border border-slate-200"
        >
          <i data-lucide="building-2" class="w-3.5 h-3.5 text-[#0B2D6B]"></i>
          <span>San Bartolome (Main Campus)</span>
        </button>
        <button 
          onclick="setCampusFilter('San Francisco')" 
          id="campus-pill-sf"
          class="campus-pill px-3.5 py-1.5 rounded-xl text-xs font-bold transition-all shrink-0 flex items-center gap-1.5 bg-slate-100 text-slate-700 hover:bg-red-50 hover:text-[#C8102E] border border-slate-200"
        >
          <i data-lucide="map-pin" class="w-3.5 h-3.5 text-[#C8102E]"></i>
          <span>San Francisco</span>
        </button>
        <button 
          onclick="setCampusFilter('Batasan Hills')" 
          id="campus-pill-bh"
          class="campus-pill px-3.5 py-1.5 rounded-xl text-xs font-bold transition-all shrink-0 flex items-center gap-1.5 bg-slate-100 text-slate-700 hover:bg-amber-50 hover:text-amber-900 border border-slate-200"
        >
          <i data-lucide="map-pin" class="w-3.5 h-3.5 text-amber-500"></i>
          <span>Batasan Hills</span>
        </button>
      </div>
    </section>

    <!-- Filter & Navigation Bar -->
    <section class="mb-6 space-y-4">
      <!-- Primary Type Tabs + Sort Controls -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-200 pb-3">
        <!-- Main Type Tabs -->
        <div class="flex items-center gap-1.5 overflow-x-auto no-scrollbar" role="tablist">
          <button 
            onclick="setTypeFilter('all')" 
            id="tab-all"
            class="type-tab px-4 py-2 rounded-xl text-sm font-bold transition-all flex items-center gap-2 shrink-0 bg-[#0B2D6B] text-white shadow-xs"
          >
            <i data-lucide="layout-grid" class="w-4 h-4"></i>
            <span>All Listings</span>
          </button>
          <button 
            onclick="setTypeFilter('item')" 
            id="tab-item"
            class="type-tab px-4 py-2 rounded-xl text-sm font-bold transition-all flex items-center gap-2 shrink-0 bg-white text-slate-600 hover:bg-blue-50 hover:text-[#0B2D6B] border border-slate-200"
          >
            <i data-lucide="shopping-bag" class="w-4 h-4"></i>
            <span>Items for Sale</span>
          </button>
          <button 
            onclick="setTypeFilter('service')" 
            id="tab-service"
            class="type-tab px-4 py-2 rounded-xl text-sm font-bold transition-all flex items-center gap-2 shrink-0 bg-white text-slate-600 hover:bg-red-50 hover:text-[#C8102E] border border-slate-200"
          >
            <i data-lucide="wrench" class="w-4 h-4"></i>
            <span>Campus Services</span>
          </button>
          <button 
            onclick="setTypeFilter('saved')" 
            id="tab-saved"
            class="type-tab px-4 py-2 rounded-xl text-sm font-bold transition-all flex items-center gap-2 shrink-0 bg-white text-slate-600 hover:bg-slate-100 border border-slate-200"
          >
            <i data-lucide="heart" class="w-4 h-4"></i>
            <span>Saved Items</span>
          </button>
          <button 
            onclick="setTypeFilter('mine')" 
            id="tab-mine"
            class="type-tab px-4 py-2 rounded-xl text-sm font-bold transition-all flex items-center gap-2 shrink-0 bg-white text-slate-600 hover:bg-slate-100 border border-slate-200"
          >
            <i data-lucide="user-check" class="w-4 h-4"></i>
            <span>My Listings</span>
          </button>
        </div>

        <!-- Sort & Availability Controls -->
        <div class="flex items-center gap-2 shrink-0">
          <label class="inline-flex items-center gap-1.5 text-xs font-semibold text-slate-700 bg-white border border-slate-200 px-3 py-2 rounded-xl cursor-pointer select-none">
            <input type="checkbox" id="hide-sold-checkbox" onchange="renderListings()" checked class="rounded text-[#0B2D6B] focus:ring-[#0B2D6B]">
            <span>Available only</span>
          </label>

          <div class="relative">
            <select id="sort-select" onchange="renderListings()" aria-label="Sort listings" class="appearance-none bg-white border border-slate-200 rounded-xl pl-3 pr-8 py-2 text-xs font-bold text-[#0B2D6B] focus:outline-none focus:border-[#0B2D6B] cursor-pointer">
              <option value="newest">Sort: Newest First</option>
              <option value="price-asc">Price: Low to High</option>
              <option value="price-desc">Price: High to Low</option>
            </select>
            <i data-lucide="chevron-down" class="w-3.5 h-3.5 text-[#0B2D6B] absolute right-2.5 top-1/2 -translate-y-1/2 pointer-events-none"></i>
          </div>
        </div>
      </div>

      <!-- Sub-Category Pills -->
      <div id="category-pills-container" class="flex items-center gap-2 overflow-x-auto no-scrollbar py-1">
        <!-- Populated dynamically via JS -->
      </div>
    </section>

    <!-- Results Summary Bar -->
    <div class="flex items-center justify-between mb-4">
      <p id="results-count-text" class="text-sm font-semibold text-slate-700">Showing all QCU campus listings</p>
      <button id="reset-filters-link" onclick="resetAllFilters()" class="hidden text-xs font-bold text-[#C8102E] hover:text-red-800 underline">
        Reset all filters
      </button>
    </div>

    <!-- Listings Grid -->
    <section id="listings-grid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5">
      <!-- Cards injected dynamically -->
    </section>

    <!-- Empty State -->
    <section id="empty-state" class="hidden bg-white rounded-2xl border border-slate-200 p-12 text-center max-w-lg mx-auto my-8 shadow-xs">
      <div class="w-16 h-16 rounded-2xl bg-blue-50 text-[#0B2D6B] flex items-center justify-center mx-auto mb-4 border border-blue-100">
        <i data-lucide="search-x" class="w-8 h-8"></i>
      </div>
      <h3 class="text-lg font-extrabold text-slate-900 mb-1">No QCU campus listings found</h3>
      <p class="text-sm text-slate-500 mb-5">Try switching to "All Campuses", clearing search keywords, or be the first QCU student to post this item or service!</p>
      <div class="flex items-center justify-center gap-3">
        <button onclick="resetAllFilters()" class="px-4 py-2 rounded-xl border border-slate-200 text-sm font-bold text-slate-700 hover:bg-slate-50 transition-colors">
          Show All Campuses
        </button>
        <button onclick="openPostModal()" class="px-4 py-2 rounded-xl bg-[#C8102E] text-white text-sm font-bold hover:bg-red-700 transition-colors">
          + Post Listing
        </button>
      </div>
    </section>

  </main>

  <!-- Footer -->
  <footer class="bg-[#0B2D6B] text-white border-t-4 border-yellow-400 mt-16 py-8">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-blue-100">
      <div class="flex flex-wrap items-center gap-2">
        <span class="font-extrabold text-white">QCU Student Marketplace</span>
        <span class="text-yellow-400">•</span>
        <span>San Bartolome • San Francisco • Batasan Hills</span>
      </div>
      <div class="flex items-center gap-4">
        <span class="inline-flex items-center gap-1 text-yellow-300 font-bold">
          <i data-lucide="shield-check" class="w-4 h-4"></i> Safe QCU Campus Meetups Only
        </span>
        <button onclick="restoreDemoData()" class="text-blue-200 hover:text-yellow-300 underline transition-colors">
          Reset Demo Data
        </button>
      </div>
    </div>
  </footer>

  <!-- ===================================================================== -->
  <!-- MODAL 1: POST NEW LISTING MODAL                                       -->
  <!-- ===================================================================== -->
  <div id="post-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-slate-900/65 backdrop-blur-xs overflow-y-auto">
    <div class="bg-white rounded-2xl shadow-2xl border border-slate-200 w-full max-w-2xl overflow-hidden my-auto animate-modal">
      <!-- Modal Header -->
      <div class="px-6 py-4 bg-gradient-to-r from-[#0B2D6B] to-[#173F8A] text-white border-b-2 border-yellow-400 flex items-center justify-between">
        <div class="flex items-center gap-2.5">
          <div class="w-8 h-8 rounded-lg bg-[#C8102E] text-white flex items-center justify-center border border-yellow-300/50">
            <i data-lucide="plus" class="w-5 h-5"></i>
          </div>
          <div>
            <h2 class="text-lg font-extrabold text-white">Create QCU Campus Listing</h2>
            <p class="text-xs text-blue-100">Visible immediately to students across QCU campuses</p>
          </div>
        </div>
        <button onclick="closePostModal()" class="p-2 rounded-lg text-blue-100 hover:text-white hover:bg-white/10 transition-colors">
          <i data-lucide="x" class="w-5 h-5"></i>
        </button>
      </div>

      <!-- Form Body -->
      <form id="post-listing-form" onsubmit="handleCreateListing(event)" class="p-6 space-y-5 max-h-[82vh] overflow-y-auto">
        
        <!-- Listing Type Selector -->
        <div>
          <label class="block text-xs font-extrabold uppercase tracking-wider text-slate-500 mb-2">What are you posting?</label>
          <div class="grid grid-cols-2 gap-3">
            <label class="cursor-pointer">
              <input type="radio" name="listingType" value="item" checked onchange="handleFormTypeSwitch()" class="peer sr-only">
              <div class="p-3.5 rounded-xl border-2 border-slate-200 peer-checked:border-[#0B2D6B] peer-checked:bg-blue-50/70 transition-all flex items-center gap-3">
                <div class="w-9 h-9 rounded-lg bg-blue-100 text-[#0B2D6B] flex items-center justify-center shrink-0">
                  <i data-lucide="shopping-bag" class="w-5 h-5"></i>
                </div>
                <div>
                  <div class="text-sm font-extrabold text-slate-900">Item for Sale</div>
                  <div class="text-[11px] text-slate-500">Books, uniforms, gadgets</div>
                </div>
              </div>
            </label>
            <label class="cursor-pointer">
              <input type="radio" name="listingType" value="service" onchange="handleFormTypeSwitch()" class="peer sr-only">
              <div class="p-3.5 rounded-xl border-2 border-slate-200 peer-checked:border-[#C8102E] peer-checked:bg-red-50/70 transition-all flex items-center gap-3">
                <div class="w-9 h-9 rounded-lg bg-red-100 text-[#C8102E] flex items-center justify-center shrink-0">
                  <i data-lucide="sparkles" class="w-5 h-5"></i>
                </div>
                <div>
                  <div class="text-sm font-extrabold text-slate-900">Campus Service</div>
                  <div class="text-[11px] text-slate-500">Tutoring, repair, editing</div>
                </div>
              </div>
            </label>
          </div>
        </div>

        <!-- Photo Upload / Realistic Sample Photo Selector -->
        <div>
          <label class="block text-xs font-extrabold uppercase tracking-wider text-slate-500 mb-2">Listing Photo or Sample Cover</label>
          <div class="flex flex-col sm:flex-row items-start sm:items-center gap-4">
            <div class="w-full sm:w-40 h-28 rounded-xl border-2 border-dashed border-blue-300 bg-slate-100 overflow-hidden flex items-center justify-center relative shrink-0">
              <img id="image-preview" src="https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=800&q=80" alt="Preview" class="w-full h-full object-cover">
            </div>
            <div class="flex-1 space-y-2.5 w-full">
              <div class="flex flex-wrap items-center gap-2">
                <label class="px-3.5 py-2 rounded-xl bg-[#0B2D6B] hover:bg-blue-900 text-white text-xs font-bold cursor-pointer inline-flex items-center gap-1.5 transition-colors shadow-xs">
                  <i data-lucide="upload" class="w-3.5 h-3.5 text-yellow-300"></i>
                  <span>Upload Photo from Device</span>
                  <input type="file" id="image-file-input" accept="image/*" onchange="handleImageUpload(event)" class="hidden">
                </label>
                <span class="text-xs text-slate-400">or pick a sample photo:</span>
              </div>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" onclick="setPresetPhoto('https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=800&q=80')" class="px-2.5 py-1 rounded-lg text-[11px] font-bold bg-blue-50 text-[#0B2D6B] hover:bg-blue-100 border border-blue-200">📚 Textbooks</button>
                <button type="button" onclick="setPresetPhoto('https://images.unsplash.com/photo-1517694712202-14dd9538aa97?auto=format&fit=crop&w=800&q=80')" class="px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-100 text-slate-800 hover:bg-slate-200 border border-slate-200">💻 Tech & Code</button>
                <button type="button" onclick="setPresetPhoto('https://images.unsplash.com/photo-1556905055-8f358a7a47b2?auto=format&fit=crop&w=800&q=80')" class="px-2.5 py-1 rounded-lg text-[11px] font-bold bg-red-50 text-[#C8102E] hover:bg-red-100 border border-red-200">👕 Uniforms</button>
                <button type="button" onclick="setPresetPhoto('https://images.unsplash.com/photo-1516035069371-29a1b244cc32?auto=format&fit=crop&w=800&q=80')" class="px-2.5 py-1 rounded-lg text-[11px] font-bold bg-amber-50 text-amber-900 hover:bg-amber-100 border border-amber-200">📸 Creative</button>
              </div>
            </div>
          </div>
        </div>

        <!-- Title & Category -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label for="input-title" class="block text-xs font-bold text-slate-700 mb-1">Listing Title *</label>
            <input type="text" id="input-title" required placeholder="e.g., QCU PE Uniform (Medium) or BSIT Tutoring" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:border-[#0B2D6B] focus:ring-2 focus:ring-blue-600/15">
          </div>
          <div>
            <label for="input-category" class="block text-xs font-bold text-slate-700 mb-1">Category *</label>
            <select id="input-category" required class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm bg-white focus:outline-none focus:border-[#0B2D6B]">
              <!-- Dynamically populated based on Item vs Service -->
            </select>
          </div>
        </div>

        <!-- Price & Condition/Rate -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label for="input-price" class="block text-xs font-bold text-slate-700 mb-1">
              Price (₱ PHP) *
            </label>
            <input type="number" id="input-price" required min="0" step="any" placeholder="e.g., 350" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:border-[#0B2D6B] focus:ring-2 focus:ring-blue-600/15">
          </div>
          <div>
            <label for="input-tag" id="label-tag" class="block text-xs font-bold text-slate-700 mb-1">Item Condition *</label>
            <select id="input-tag" required class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm bg-white focus:outline-none focus:border-[#0B2D6B]">
              <!-- Dynamically populated -->
            </select>
          </div>
        </div>

        <!-- QCU Campus & Meetup Location -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label for="input-campus" class="block text-xs font-bold text-slate-700 mb-1">QCU Campus *</label>
            <select id="input-campus" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm bg-white font-semibold text-[#0B2D6B] focus:outline-none focus:border-[#0B2D6B]">
              <option value="San Bartolome (Main Campus)">San Bartolome (Main Campus)</option>
              <option value="San Francisco">San Francisco</option>
              <option value="Batasan Hills">Batasan Hills</option>
            </select>
          </div>
          <div>
            <label for="input-meetup" class="block text-xs font-bold text-slate-700 mb-1">Campus Meetup Spot *</label>
            <input type="text" id="input-meetup" required placeholder="e.g., QCU Main Gate / Yellow Building Lobby" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:border-[#0B2D6B]">
          </div>
        </div>

        <!-- Student Seller Info -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label for="input-seller" class="block text-xs font-bold text-slate-700 mb-1">Your Name *</label>
            <input type="text" id="input-seller" required placeholder="e.g., Angela Bautista" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:border-[#0B2D6B]">
          </div>
          <div>
            <label for="input-major" class="block text-xs font-bold text-slate-700 mb-1">QCU Program & Year Level *</label>
            <input type="text" id="input-major" required placeholder="e.g., BSIT • 3rd Year" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:border-[#0B2D6B]">
          </div>
        </div>

        <!-- Description -->
        <div>
          <label for="input-description" class="block text-xs font-bold text-slate-700 mb-1">Description & Details *</label>
          <textarea id="input-description" rows="3" required placeholder="Include size, edition, inclusions, class schedule availability, or portfolio details..." class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm focus:outline-none focus:border-[#0B2D6B]"></textarea>
        </div>

        <!-- Submit Footer -->
        <div class="pt-2 flex items-center justify-end gap-3 border-t border-slate-100">
          <button type="button" onclick="closePostModal()" class="px-4 py-2.5 rounded-xl border border-slate-200 text-sm font-bold text-slate-600 hover:bg-slate-50 transition-colors">
            Cancel
          </button>
          <button type="submit" class="px-5 py-2.5 rounded-xl bg-[#C8102E] hover:bg-red-700 text-white text-sm font-bold shadow-md shadow-red-700/20 flex items-center gap-2 transition-all">
            <i data-lucide="check-circle" class="w-4 h-4 text-yellow-300"></i>
            <span>Publish to QCU</span>
          </button>
        </div>

      </form>
    </div>
  </div>

  <!-- ===================================================================== -->
  <!-- MODAL 2: LISTING DETAIL, SAFETY TIPS & INQUIRY MODAL                  -->
  <!-- ===================================================================== -->
  <div id="detail-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-slate-900/65 backdrop-blur-xs overflow-y-auto">
    <div id="detail-modal-content" class="bg-white rounded-2xl shadow-2xl border border-slate-200 w-full max-w-3xl overflow-hidden my-auto animate-modal">
      <!-- Populated dynamically when a card is clicked -->
    </div>
  </div>

  <script>
    // =========================================================================
    // 1. STATE & CONSTANTS (QCU EDITION)
    // =========================================================================
    const STORAGE_KEY = 'qcu_student_marketplace_listings_v1';
    const SAVED_KEY = 'qcu_student_marketplace_saved_v1';

    const FALLBACK_IMAGE = 'https://images.unsplash.com/photo-1523240795612-9a054b0db644?auto=format&fit=crop&w=800&q=80';

    const ITEM_CATEGORIES = ['Textbooks', 'Electronics', 'Uniforms & Clothing', 'Study Gear', 'Dorm & Essentials'];
    const SERVICE_CATEGORIES = ['Tutoring', 'Tech & Laptop Repair', 'Photography & Media', 'Design & Editing', 'Errands & Printing'];

    const ITEM_CONDITIONS = ['Brand New', 'Like New', 'Good Condition', 'Fair / Used'];
    const SERVICE_RATES = ['Per Hour', 'Per Session', 'Per Project', 'Fixed Rate'];

    const DEFAULT_LISTINGS = [
      {
        id: 'qcu-101',
        type: 'item',
        title: 'Casio fx-991EX ClassWiz Scientific Calculator',
        category: 'Study Gear',
        pricePHP: 850,
        tag: 'Like New',
        campus: 'San Bartolome (Main Campus)',
        meetup: 'QCU Main Gate / Yellow Building Lobby',
        sellerName: 'Paolo Mendoza',
        sellerMajor: 'BSIE • 3rd Year',
        description: 'Original Casio ClassWiz used for 1 semester in Engineering Mechanics and Calculus. Crisp LCD screen, solar + battery working 100%, includes hard slide case.',
        image: 'https://images.unsplash.com/photo-1611125832047-1d7ad1e8e48f?auto=format&fit=crop&w=800&q=80',
        createdAt: Date.now() - 1000 * 60 * 35,
        status: 'available',
        isMine: false
      },
      {
        id: 'qcu-102',
        type: 'service',
        title: 'BSIT Java, Web Dev & Capstone System Tutoring',
        category: 'Tutoring',
        pricePHP: 200,
        tag: 'Per Hour',
        campus: 'San Bartolome (Main Campus)',
        meetup: 'QCU Library 2nd Floor or Online Meet',
        sellerName: 'Clarissa Mae Reyes',
        sellerMajor: 'BSIT • 4th Year (Dean’s Lister)',
        description: 'Need help debugging your OOP Java project, PHP/MySQL CRUD, or React/Tailwind frontend? I offer patient 1-on-1 code walkthroughs and database ERD reviews for 1st to 3rd year BSIT students.',
        image: 'https://images.unsplash.com/photo-1517694712202-14dd9538aa97?auto=format&fit=crop&w=800&q=80',
        createdAt: Date.now() - 1000 * 60 * 95,
        status: 'available',
        isMine: false
      },
      {
        id: 'qcu-103',
        type: 'item',
        title: 'Official QCU PE Uniform Set (Top + Jogging Pants)',
        category: 'Uniforms & Clothing',
        pricePHP: 420,
        tag: 'Good Condition',
        campus: 'San Francisco',
        meetup: 'San Francisco Campus Guardhouse / Canteen',
        sellerName: 'Jessa Marie Tolentino',
        sellerMajor: 'BSENTREP • 2nd Year',
        description: 'Size Large QCU PE shirt and jogging pants. No stains, intact print, freshly washed and ironed. Selling because I already finished PE 1-4.',
        image: 'https://images.unsplash.com/photo-1556905055-8f358a7a47b2?auto=format&fit=crop&w=800&q=80',
        createdAt: Date.now() - 1000 * 60 * 60 * 3,
        status: 'available',
        isMine: false
      },
      {
        id: 'qcu-104',
        type: 'service',
        title: 'Laptop Reformat, SSD Upgrade & MS Office Setup',
        category: 'Tech & Laptop Repair',
        pricePHP: 350,
        tag: 'Fixed Rate',
        campus: 'Batasan Hills',
        meetup: 'Batasan Hills Covered Court / Student Lounge',
        sellerName: 'Mark Christian Ramos',
        sellerMajor: 'BSIT • 3rd Year',
        description: 'Speed up your laggy school laptop before finals! Clean Windows 10/11 installation, essential student software setup, thermal paste repasting, and RAM/SSD installation.',
        image: 'https://images.unsplash.com/photo-1588702547923-7093a6c3ba33?auto=format&fit=crop&w=800&q=80',
        createdAt: Date.now() - 1000 * 60 * 60 * 5,
        status: 'available',
        isMine: false
      },
      {
        id: 'qcu-105',
        type: 'item',
        title: 'Financial Accounting & Reporting Textbook (2024 Ed.)',
        category: 'Textbooks',
        pricePHP: 380,
        tag: 'Like New',
        campus: 'San Francisco',
        meetup: 'San Francisco Campus Library',
        sellerName: 'Katrina Villanueva',
        sellerMajor: 'BSA • 3rd Year',
        description: 'Clean pages with minimal pencil highlights on Chapter 1-3 only. Plastic-covered since day one. Super helpful for BSA and BSMA students.',
        image: 'https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=800&q=80',
        createdAt: Date.now() - 1000 * 60 * 60 * 8,
        status: 'available',
        isMine: false
      },
      {
        id: 'qcu-106',
        type: 'item',
        title: 'Logitech Pebble Wireless Mouse + Mechanical Keyboard',
        category: 'Electronics',
        pricePHP: 1150,
        tag: 'Good Condition',
        campus: 'Batasan Hills',
        meetup: 'Batasan Hills Campus Main Entrance',
        sellerName: 'Rafael Adrian Cruz',
        sellerMajor: 'BSIT • 2nd Year',
        description: '65% compact mechanical keyboard (red switches, quiet enough for library use) bundled with silent wireless mouse. Includes USB-C cable and dongle.',
        image: 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=800&q=80',
        createdAt: Date.now() - 1000 * 60 * 60 * 14,
        status: 'available',
        isMine: false
      },
      {
        id: 'qcu-107',
        type: 'service',
        title: 'Org Pubmat, Infographic & Pitch Deck Design',
        category: 'Design & Editing',
        pricePHP: 180,
        tag: 'Per Project',
        campus: 'San Bartolome (Main Campus)',
        meetup: 'Online / San Bartolome Admin Lobby',
        sellerName: 'Bea Nicole Santos',
        sellerMajor: 'BSENTREP • 3rd Year',
        description: 'Need eye-catching event posters for your QCU student organization or clean slides for your Entrepreneurship product pitch? Fast 24-hour turnaround with editable Canva/Figma links.',
        image: 'https://images.unsplash.com/photo-1626785774573-4b799315345d?auto=format&fit=crop&w=800&q=80',
        createdAt: Date.now() - 1000 * 60 * 60 * 20,
        status: 'available',
        isMine: false
      },
      {
        id: 'qcu-108',
        type: 'item',
        title: 'Engineering Drawing T-Square, Triangles & Tube Set',
        category: 'Study Gear',
        pricePHP: 450,
        tag: 'Good Condition',
        campus: 'San Bartolome (Main Campus)',
        meetup: 'San Bartolome Engineering Building',
        sellerName: 'Joshua Emmanuel Lim',
        sellerMajor: 'BSECE • 2nd Year',
        description: 'Complete drafting kit with 24-inch acrylic T-square, 30/60 and 45-degree triangles, compass, and expandable blueprint tube.',
        image: 'https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=800&q=80',
        createdAt: Date.now() - 1000 * 60 * 60 * 26,
        status: 'available',
        isMine: false
      },
      {
        id: 'qcu-109',
        type: 'service',
        title: 'Graduation & Org Event Portrait Photography',
        category: 'Photography & Media',
        pricePHP: 500,
        tag: 'Per Session',
        campus: 'San Francisco',
        meetup: 'San Francisco Campus Grounds / Park',
        sellerName: 'Miguel Angelo Torres',
        sellerMajor: 'BSIT • 4th Year',
        description: '1-hour outdoor portrait shoot with Sony mirrorless camera. Includes 20 color-graded high-res photos delivered via Google Drive within 48 hours.',
        image: 'https://images.unsplash.com/photo-1516035069371-29a1b244cc32?auto=format&fit=crop&w=800&q=80',
        createdAt: Date.now() - 1000 * 60 * 60 * 32,
        status: 'available',
        isMine: false
      },
      {
        id: 'qcu-110',
        type: 'item',
        title: 'Rechargeable LED Study Desk Lamp with Phone Stand',
        category: 'Dorm & Essentials',
        pricePHP: 250,
        tag: 'Brand New',
        campus: 'Batasan Hills',
        meetup: 'Batasan Hills Canteen Area',
        sellerName: 'Aira Mae Pascual',
        sellerMajor: 'BSA • 1st Year',
        description: '3 brightness modes (warm, daylight, cool white) with built-in pen holder and USB charging cable. Great for late-night exam reviewers.',
        image: 'https://images.unsplash.com/photo-1534073828943-f801091bb18c?auto=format&fit=crop&w=800&q=80',
        createdAt: Date.now() - 1000 * 60 * 60 * 40,
        status: 'available',
        isMine: false
      }
    ];

    let listings = [];
    let savedIds = [];
    let activeCampusFilter = 'all'; // Default: All Campuses
    let activeTypeFilter = 'all';
    let activeCategoryFilter = 'All';
    let currentModalListingId = null;

    // =========================================================================
    // 2. INITIALIZATION & STORAGE
    // =========================================================================
    function initApp() {
      try {
        const storedListings = localStorage.getItem(STORAGE_KEY);
        listings = storedListings ? JSON.parse(storedListings) : [...DEFAULT_LISTINGS];
        if (!storedListings) {
          saveListingsToStorage();
        }

        const storedSaved = localStorage.getItem(SAVED_KEY);
        savedIds = storedSaved ? JSON.parse(storedSaved) : ['qcu-101', 'qcu-102'];
      } catch (err) {
        console.error('Storage initialization fallback:', err);
        listings = [...DEFAULT_LISTINGS];
        savedIds = [];
      }

      // Ensure All Campuses is default on load
      activeCampusFilter = 'all';
      syncCampusUI();
      updateSavedBadge();
      renderCategoryPills();
      handleFormTypeSwitch();
      renderListings();
      lucide.createIcons();
    }

    function saveListingsToStorage() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(listings));
      } catch (err) {
        console.warn('Could not save listings to localStorage:', err);
      }
    }

    function saveBookmarksToStorage() {
      try {
        localStorage.setItem(SAVED_KEY, JSON.stringify(savedIds));
      } catch (err) {
        console.warn('Could not save bookmarks to localStorage:', err);
      }
    }

    function restoreDemoData() {
      listings = [...DEFAULT_LISTINGS];
      savedIds = ['qcu-101', 'qcu-102'];
      saveListingsToStorage();
      saveBookmarksToStorage();
      resetAllFilters();
      updateSavedBadge();
      showToast('QCU demo listings restored!', 'info');
    }

    // =========================================================================
    // 3. CAMPUS FILTERING (ALL CAMPUSES DEFAULT)
    // =========================================================================
    function setCampusFilter(campusValue) {
      activeCampusFilter = campusValue;
      syncCampusUI();
      renderListings();
    }

    function handleCampusDropdownChange() {
      const dropdown = document.getElementById('campus-selector');
      activeCampusFilter = dropdown.value;
      syncCampusUI();
      renderListings();
    }

    function syncCampusUI() {
      const dropdown = document.getElementById('campus-selector');
      if (dropdown) {
        dropdown.value = activeCampusFilter;
      }

      const pillMap = {
        'all': document.getElementById('campus-pill-all'),
        'San Bartolome (Main Campus)': document.getElementById('campus-pill-sb'),
        'San Francisco': document.getElementById('campus-pill-sf'),
        'Batasan Hills': document.getElementById('campus-pill-bh')
      };

      Object.entries(pillMap).forEach(([key, el]) => {
        if (!el) return;
        if (key === activeCampusFilter) {
          el.className = 'campus-pill px-3.5 py-1.5 rounded-xl text-xs font-bold transition-all shrink-0 flex items-center gap-1.5 bg-[#0B2D6B] text-white shadow-xs border border-[#0B2D6B]';
        } else {
          el.className = 'campus-pill px-3.5 py-1.5 rounded-xl text-xs font-bold transition-all shrink-0 flex items-center gap-1.5 bg-slate-100 text-slate-700 hover:bg-blue-50 hover:text-[#0B2D6B] border border-slate-200';
        }
      });
    }

    function getCampusBadgeStyle(campus) {
      if (campus === 'San Bartolome (Main Campus)') {
        return 'bg-blue-50 text-[#0B2D6B] border-blue-200';
      }
      if (campus === 'San Francisco') {
        return 'bg-red-50 text-[#C8102E] border-red-200';
      }
      if (campus === 'Batasan Hills') {
        return 'bg-amber-50 text-amber-900 border-amber-300';
      }
      return 'bg-slate-100 text-slate-700 border-slate-200';
    }

    // =========================================================================
    // 4. PRICE & DATE FORMATTING HELPERS
    // =========================================================================
    function formatPrice(pricePHP) {
      if (pricePHP === 0) return 'FREE';
      return '₱' + Number(pricePHP).toLocaleString('en-PH', { maximumFractionDigits: 0 });
    }

    function timeAgo(timestamp) {
      const seconds = Math.floor((Date.now() - timestamp) / 1000);
      if (seconds < 60) return 'Just now';
      const minutes = Math.floor(seconds / 60);
      if (minutes < 60) return `${minutes}m ago`;
      const hours = Math.floor(minutes / 60);
      if (hours < 24) return `${hours}h ago`;
      const days = Math.floor(hours / 24);
      return `${days}d ago`;
    }

    // =========================================================================
    // 5. FILTERING, TABS & CATEGORY PILLS
    // =========================================================================
    function setTypeFilter(type) {
      activeTypeFilter = type;
      activeCategoryFilter = 'All';

      // Update Tab Styles
      document.querySelectorAll('.type-tab').forEach(tab => {
        tab.className = 'type-tab px-4 py-2 rounded-xl text-sm font-bold transition-all flex items-center gap-2 shrink-0 bg-white text-slate-600 hover:bg-slate-100 border border-slate-200';
      });
      const activeTab = document.getElementById(`tab-${type}`);
      if (activeTab) {
        const activeColor = type === 'service' ? 'bg-[#C8102E] border-[#C8102E]' : 'bg-[#0B2D6B] border-[#0B2D6B]';
        activeTab.className = `type-tab px-4 py-2 rounded-xl text-sm font-bold transition-all flex items-center gap-2 shrink-0 ${activeColor} text-white shadow-xs`;
      }

      renderCategoryPills();
      renderListings();
    }

    function setCategoryFilter(category) {
      activeCategoryFilter = category;
      renderCategoryPills();
      renderListings();
    }

    function renderCategoryPills() {
      const container = document.getElementById('category-pills-container');
      let categories = ['All'];

      if (activeTypeFilter === 'item') {
        categories = ['All', ...ITEM_CATEGORIES];
      } else if (activeTypeFilter === 'service') {
        categories = ['All', ...SERVICE_CATEGORIES];
      } else {
        categories = ['All', ...ITEM_CATEGORIES, ...SERVICE_CATEGORIES];
      }

      container.innerHTML = categories.map(cat => {
        const isActive = activeCategoryFilter === cat;
        const classes = isActive
          ? 'bg-[#0B2D6B] text-white border-[#0B2D6B] shadow-xs'
          : 'bg-white text-slate-600 border-slate-200 hover:border-[#0B2D6B] hover:text-[#0B2D6B]';
        return `
          <button 
            onclick="setCategoryFilter('${cat.replace(/'/g, "\\'")}')" 
            class="px-3.5 py-1.5 rounded-full text-xs font-bold border transition-all shrink-0 ${classes}"
          >
            ${cat}
          </button>
        `;
      }).join('');
    }

    function toggleSavedHubView() {
      if (activeTypeFilter === 'saved') {
        setTypeFilter('all');
      } else {
        setTypeFilter('saved');
      }
    }

    function clearSearch() {
      document.getElementById('search-input').value = '';
      renderListings();
    }

    function resetAllFilters() {
      document.getElementById('search-input').value = '';
      document.getElementById('hide-sold-checkbox').checked = true;
      document.getElementById('sort-select').value = 'newest';
      activeCampusFilter = 'all';
      syncCampusUI();
      setTypeFilter('all');
    }

    function updateSavedBadge() {
      const badge = document.getElementById('saved-count-badge');
      const mineCount = listings.filter(l => l.isMine).length;
      badge.textContent = savedIds.length + mineCount;
    }

    // =========================================================================
    // 6. RENDERING LISTING CARDS
    // =========================================================================
    function renderListings() {
      const grid = document.getElementById('listings-grid');
      const emptyState = document.getElementById('empty-state');
      const searchInput = document.getElementById('search-input');
      const clearSearchBtn = document.getElementById('clear-search-btn');
      const hideSold = document.getElementById('hide-sold-checkbox').checked;
      const sortBy = document.getElementById('sort-select').value;
      const query = searchInput.value.trim().toLowerCase();

      // Show/hide clear search button
      if (query.length > 0) {
        clearSearchBtn.classList.remove('hidden');
      } else {
        clearSearchBtn.classList.add('hidden');
      }

      // Update Hero active count
      const activeTotal = listings.filter(l => l.status === 'available').length;
      document.getElementById('stat-total').textContent = activeTotal;

      // Filter logic
      let filtered = listings.filter(item => {
        if (activeCampusFilter !== 'all' && item.campus !== activeCampusFilter) return false;
        if (hideSold && item.status !== 'available') return false;
        if (activeTypeFilter === 'item' && item.type !== 'item') return false;
        if (activeTypeFilter === 'service' && item.type !== 'service') return false;
        if (activeTypeFilter === 'saved' && !savedIds.includes(item.id)) return false;
        if (activeTypeFilter === 'mine' && !item.isMine) return false;
        if (activeCategoryFilter !== 'All' && item.category !== activeCategoryFilter) return false;

        if (query) {
          const haystack = `${item.title} ${item.description} ${item.category} ${item.sellerName} ${item.sellerMajor} ${item.meetup} ${item.campus}`.toLowerCase();
          if (!haystack.includes(query)) return false;
        }
        return true;
      });

      // Sort logic
      filtered.sort((a, b) => {
        if (sortBy === 'price-asc') return a.pricePHP - b.pricePHP;
        if (sortBy === 'price-desc') return b.pricePHP - a.pricePHP;
        return b.createdAt - a.createdAt;
      });

      // Results summary text & reset link
      const resultsText = document.getElementById('results-count-text');
      const resetLink = document.getElementById('reset-filters-link');
      const isFiltered = activeCampusFilter !== 'all' || activeTypeFilter !== 'all' || activeCategoryFilter !== 'All' || query !== '' || !hideSold;
      
      const campusLabel = activeCampusFilter === 'all' ? 'all QCU campuses' : activeCampusFilter;
      resultsText.textContent = `Showing ${filtered.length} ${filtered.length === 1 ? 'listing' : 'listings'} from ${campusLabel}`;
      if (isFiltered) {
        resetLink.classList.remove('hidden');
      } else {
        resetLink.classList.add('hidden');
      }

      // Render cards or empty state
      if (filtered.length === 0) {
        grid.innerHTML = '';
        grid.classList.add('hidden');
        emptyState.classList.remove('hidden');
        lucide.createIcons();
        return;
      }

      emptyState.classList.add('hidden');
      grid.classList.remove('hidden');

      grid.innerHTML = filtered.map(item => {
        const isSaved = savedIds.includes(item.id);
        const isSold = item.status !== 'available';
        const isService = item.type === 'service';

        const typeBadge = isService
          ? `<span class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg text-[11px] font-extrabold bg-[#C8102E] text-white shadow-xs"><i data-lucide="wrench" class="w-3 h-3 text-yellow-300"></i> SERVICE</span>`
          : `<span class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg text-[11px] font-extrabold bg-[#0B2D6B] text-white shadow-xs"><i data-lucide="shopping-bag" class="w-3 h-3 text-yellow-300"></i> ITEM</span>`;

        const statusOverlay = isSold
          ? `<div class="absolute inset-0 bg-slate-900/65 backdrop-blur-[1px] flex items-center justify-center z-10">
               <span class="px-3.5 py-1.5 rounded-xl bg-yellow-400 text-[#0B2D6B] text-xs font-black uppercase tracking-wider shadow-lg">
                 ${isService ? 'Booked / Unavailable' : 'Sold Out'}
               </span>
             </div>`
          : '';

        const mineBadge = item.isMine
          ? `<span class="px-2 py-0.5 rounded-md text-[10px] font-extrabold bg-yellow-400 text-[#0B2D6B] border border-amber-400">YOUR POST</span>`
          : '';

        const campusBadgeClass = getCampusBadgeStyle(item.campus);

        return `
          <article onclick="openDetailModal('${item.id}')" class="group bg-white rounded-2xl border border-slate-200 hover:border-[#0B2D6B]/50 shadow-xs hover:shadow-xl hover:-translate-y-0.5 transition-all duration-200 overflow-hidden flex flex-col cursor-pointer">
            <!-- Card Image Header -->
            <div class="relative h-48 bg-slate-100 overflow-hidden">
              ${statusOverlay}
              <img 
                src="${item.image}" 
                alt="${escapeHtml(item.title)}" 
                onerror="this.onerror=null;this.src='${FALLBACK_IMAGE}';"
                class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
              />
              <!-- Top Left Type Badge -->
              <div class="absolute top-3 left-3 z-20 flex items-center gap-1.5">
                ${typeBadge}
                ${mineBadge}
              </div>
              <!-- Top Right Bookmark Button -->
              <button 
                type="button"
                onclick="event.stopPropagation(); toggleSaveListing('${item.id}')"
                aria-label="Save listing"
                class="absolute top-3 right-3 z-20 w-9 h-9 rounded-xl bg-white/95 hover:bg-white text-slate-700 shadow-sm flex items-center justify-center transition-transform active:scale-90"
              >
                <i data-lucide="heart" class="w-4 h-4 ${isSaved ? 'fill-[#C8102E] text-[#C8102E]' : 'text-slate-600'}"></i>
              </button>
              <!-- Bottom Left Category Pill -->
              <div class="absolute bottom-2.5 left-3 z-20">
                <span class="px-2.5 py-1 rounded-lg bg-slate-900/80 backdrop-blur-xs text-white text-[11px] font-semibold">
                  ${escapeHtml(item.category)}
                </span>
              </div>
            </div>

            <!-- Card Body -->
            <div class="p-4 flex-1 flex flex-col justify-between">
              <div>
                <!-- QCU Campus Pill -->
                <div class="mb-2">
                  <span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[11px] font-bold border ${campusBadgeClass}">
                    <i data-lucide="map-pin" class="w-3 h-3 shrink-0"></i>
                    <span>${escapeHtml(item.campus)}</span>
                  </span>
                </div>

                <!-- Price & Tag -->
                <div class="flex items-baseline justify-between gap-2 mb-1">
                  <span class="text-lg font-black ${isService ? 'text-[#C8102E]' : 'text-[#0B2D6B]'}">${formatPrice(item.pricePHP)}</span>
                  <span class="text-[11px] font-bold px-2 py-0.5 rounded-md bg-slate-100 text-slate-700 border border-slate-200">${escapeHtml(item.tag)}</span>
                </div>

                <!-- Title -->
                <h3 class="text-sm font-extrabold text-slate-900 group-hover:text-[#0B2D6B] transition-colors line-clamp-2 mb-1.5">
                  ${escapeHtml(item.title)}
                </h3>

                <!-- Meetup Spot -->
                <p class="text-xs text-slate-500 flex items-center gap-1 mb-3 truncate">
                  <i data-lucide="navigation" class="w-3.5 h-3.5 text-[#C8102E] shrink-0"></i>
                  <span class="truncate">${escapeHtml(item.meetup)}</span>
                </p>
              </div>

              <!-- Seller Footer -->
              <div class="pt-3 border-t border-slate-100 flex items-center justify-between gap-2">
                <div class="flex items-center gap-2 min-w-0">
                  <div class="w-7 h-7 rounded-full bg-gradient-to-br from-[#0B2D6B] to-[#C8102E] text-white font-bold text-xs flex items-center justify-center shrink-0">
                    ${escapeHtml(item.sellerName.charAt(0).toUpperCase())}
                  </div>
                  <div class="min-w-0">
                    <div class="text-xs font-bold text-slate-800 truncate">${escapeHtml(item.sellerName)}</div>
                    <div class="text-[10px] font-medium text-slate-400 truncate">${escapeHtml(item.sellerMajor)}</div>
                  </div>
                </div>
                <span class="text-[11px] font-medium text-slate-400 shrink-0">${timeAgo(item.createdAt)}</span>
              </div>
            </div>
          </article>
        `;
      }).join('');

      lucide.createIcons();
    }

    // =========================================================================
    // 7. BOOKMARKING / SAVING ITEMS
    // =========================================================================
    function toggleSaveListing(id) {
      const idx = savedIds.indexOf(id);
      if (idx === -1) {
        savedIds.push(id);
        showToast('Saved to your QCU bookmarks!', 'success');
      } else {
        savedIds.splice(idx, 1);
        showToast('Removed from saved items', 'info');
      }
      saveBookmarksToStorage();
      updateSavedBadge();
      renderListings();

      if (currentModalListingId === id) {
        openDetailModal(id);
      }
    }

    // =========================================================================
    // 8. POST LISTING MODAL & IMAGE UPLOAD / PRESETS
    // =========================================================================
    function openPostModal() {
      const modal = document.getElementById('post-modal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
      document.body.style.overflow = 'hidden';
      lucide.createIcons();
    }

    function closePostModal() {
      const modal = document.getElementById('post-modal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
      document.body.style.overflow = '';
    }

    function handleFormTypeSwitch() {
      const selectedType = document.querySelector('input[name="listingType"]:checked').value;
      const categorySelect = document.getElementById('input-category');
      const tagSelect = document.getElementById('input-tag');
      const tagLabel = document.getElementById('label-tag');

      if (selectedType === 'item') {
        categorySelect.innerHTML = ITEM_CATEGORIES.map(c => `<option value="${c}">${c}</option>`).join('');
        tagLabel.textContent = 'Item Condition *';
        tagSelect.innerHTML = ITEM_CONDITIONS.map(t => `<option value="${t}">${t}</option>`).join('');
        setPresetPhoto('https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=800&q=80');
      } else {
        categorySelect.innerHTML = SERVICE_CATEGORIES.map(c => `<option value="${c}">${c}</option>`).join('');
        tagLabel.textContent = 'Service Pricing Rate *';
        tagSelect.innerHTML = SERVICE_RATES.map(t => `<option value="${t}">${t}</option>`).join('');
        setPresetPhoto('https://images.unsplash.com/photo-1517694712202-14dd9538aa97?auto=format&fit=crop&w=800&q=80');
      }
    }

    function setPresetPhoto(url) {
      document.getElementById('image-preview').src = url;
    }

    function handleImageUpload(event) {
      const file = event.target.files[0];
      if (!file) return;
      if (file.size > 3 * 1024 * 1024) {
        showToast('Please select an image smaller than 3MB.', 'error');
        return;
      }
      const reader = new FileReader();
      reader.onload = function(e) {
        document.getElementById('image-preview').src = e.target.result;
      };
      reader.readAsDataURL(file);
    }

    function handleCreateListing(event) {
      event.preventDefault();

      const type = document.querySelector('input[name="listingType"]:checked').value;
      const title = document.getElementById('input-title').value.trim();
      const category = document.getElementById('input-category').value;
      const pricePHP = Math.round(parseFloat(document.getElementById('input-price').value) || 0);
      const tag = document.getElementById('input-tag').value;
      const meetup = document.getElementById('input-meetup').value.trim();
      const campus = document.getElementById('input-campus').value;
      const sellerName = document.getElementById('input-seller').value.trim();
      const sellerMajor = document.getElementById('input-major').value.trim();
      const description = document.getElementById('input-description').value.trim();
      const image = document.getElementById('image-preview').src;

      const newListing = {
        id: 'qcu-' + Date.now(),
        type,
        title,
        category,
        pricePHP,
        tag,
        campus,
        meetup,
        sellerName,
        sellerMajor,
        description,
        image,
        createdAt: Date.now(),
        status: 'available',
        isMine: true
      };

      listings.unshift(newListing);
      saveListingsToStorage();
      updateSavedBadge();

      // Reset form & close modal
      document.getElementById('post-listing-form').reset();
      handleFormTypeSwitch();
      closePostModal();

      // Switch to All Campuses so user immediately sees their new listing
      activeCampusFilter = 'all';
      syncCampusUI();
      setTypeFilter('all');
      showToast(`Published "${title}" to QCU Student Marketplace!`, 'success');
    }

    // =========================================================================
    // 9. LISTING DETAIL & MESSAGING MODAL
    // =========================================================================
    function openDetailModal(id) {
      const item = listings.find(l => l.id === id);
      if (!item) return;

      currentModalListingId = id;
      const isSaved = savedIds.includes(item.id);
      const isService = item.type === 'service';
      const isSold = item.status !== 'available';
      const campusBadgeClass = getCampusBadgeStyle(item.campus);

      const modal = document.getElementById('detail-modal');
      const content = document.getElementById('detail-modal-content');

      content.innerHTML = `
        <div class="grid grid-cols-1 md:grid-cols-2 max-h-[88vh] overflow-y-auto">
          <!-- Left: Image & QCU Campus Safety Notice -->
          <div class="bg-slate-100 flex flex-col justify-between relative">
            <div class="relative h-64 md:h-80 bg-slate-200">
              <img 
                src="${item.image}" 
                alt="${escapeHtml(item.title)}" 
                onerror="this.onerror=null;this.src='${FALLBACK_IMAGE}';"
                class="w-full h-full object-cover"
              />
              <button onclick="closeDetailModal()" class="md:hidden absolute top-3 right-3 w-9 h-9 rounded-full bg-white/95 text-slate-800 flex items-center justify-center shadow-md">
                <i data-lucide="x" class="w-5 h-5"></i>
              </button>
              <div class="absolute top-3 left-3 flex flex-wrap items-center gap-1.5">
                <span class="px-3 py-1 rounded-xl text-xs font-extrabold text-white shadow-sm ${isService ? 'bg-[#C8102E]' : 'bg-[#0B2D6B]'}">
                  ${isService ? 'QCU Campus Service' : 'Item for Sale'}
                </span>
                <span class="px-3 py-1 rounded-xl text-xs font-bold bg-slate-900/80 text-white">
                  ${escapeHtml(item.category)}
                </span>
              </div>
            </div>

            <!-- QCU Campus Safety Card -->
            <div class="p-5 bg-blue-50/90 border-t border-blue-200 space-y-2">
              <div class="flex items-center gap-2 text-xs font-extrabold text-[#0B2D6B]">
                <i data-lucide="shield-alert" class="w-4 h-4 text-[#C8102E]"></i>
                <span>QCU Student Meetup Guidelines</span>
              </div>
              <p class="text-xs text-slate-700 leading-relaxed">
                Meet during class hours inside <strong>${escapeHtml(item.campus)}</strong> (e.g., Library, Canteen, or Main Gate). Inspect items or confirm service scope before paying cash or GCash.
              </p>
            </div>
          </div>

          <!-- Right: Details, Owner Controls & Student Chat -->
          <div class="p-6 flex flex-col justify-between space-y-5">
            <div>
              <!-- Top Bar -->
              <div class="flex items-start justify-between gap-3 mb-2">
                <span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg text-xs font-bold border ${campusBadgeClass}">
                  <i data-lucide="map-pin" class="w-3.5 h-3.5"></i> ${escapeHtml(item.campus)}
                </span>
                <button onclick="closeDetailModal()" class="hidden md:flex p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors">
                  <i data-lucide="x" class="w-5 h-5"></i>
                </button>
              </div>

              <h2 class="text-xl font-black text-slate-900 mb-2">${escapeHtml(item.title)}</h2>

              <div class="flex items-center gap-3 mb-4">
                <span class="text-2xl font-black ${isService ? 'text-[#C8102E]' : 'text-[#0B2D6B]'}">${formatPrice(item.pricePHP)}</span>
                <span class="px-2.5 py-1 rounded-lg text-xs font-bold bg-yellow-100 text-amber-900 border border-yellow-300">${escapeHtml(item.tag)}</span>
                ${isSold ? `<span class="px-2.5 py-1 rounded-lg text-xs font-extrabold bg-red-100 text-[#C8102E]">${isService ? 'Booked' : 'Sold'}</span>` : ''}
              </div>

              <!-- Meetup Info -->
              <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 mb-4 flex items-center gap-2.5 text-xs">
                <i data-lucide="navigation" class="w-4 h-4 text-[#C8102E] shrink-0"></i>
                <div>
                  <span class="text-slate-400 block text-[11px]">Preferred Campus Meetup Spot</span>
                  <span class="font-bold text-slate-800">${escapeHtml(item.meetup)}</span>
                </div>
              </div>

              <!-- Description -->
              <div class="mb-5">
                <h4 class="text-xs font-extrabold uppercase tracking-wider text-slate-400 mb-1.5">Description</h4>
                <p class="text-sm text-slate-700 leading-relaxed whitespace-pre-line">${escapeHtml(item.description)}</p>
              </div>

              <!-- Seller Profile Box -->
              <div class="p-3.5 rounded-xl border border-blue-200 bg-blue-50/40 flex items-center justify-between gap-3 mb-5">
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-full bg-gradient-to-br from-[#0B2D6B] to-[#C8102E] text-white font-black text-sm flex items-center justify-center shadow-xs">
                    ${escapeHtml(item.sellerName.charAt(0).toUpperCase())}
                  </div>
                  <div>
                    <div class="text-sm font-extrabold text-slate-900 flex items-center gap-1.5">
                      <span>${escapeHtml(item.sellerName)}</span>
                      <i data-lucide="badge-check" class="w-4 h-4 text-[#0B2D6B]" title="Verified QCU Student"></i>
                    </div>
                    <div class="text-xs font-semibold text-slate-600">${escapeHtml(item.sellerMajor)} • ${timeAgo(item.createdAt)}</div>
                  </div>
                </div>
                <button 
                  type="button"
                  onclick="toggleSaveListing('${item.id}')" 
                  class="px-3 py-1.5 rounded-xl border text-xs font-bold flex items-center gap-1.5 transition-colors ${isSaved ? 'bg-red-50 border-red-200 text-[#C8102E]' : 'bg-white border-slate-200 text-slate-700 hover:bg-slate-50'}"
                >
                  <i data-lucide="heart" class="w-3.5 h-3.5 ${isSaved ? 'fill-[#C8102E] text-[#C8102E]' : ''}"></i>
                  <span>${isSaved ? 'Saved' : 'Save'}</span>
                </button>
              </div>
            </div>

            <!-- Action Section: Owner Controls OR Student Inquiry Form -->
            ${item.isMine ? `
              <div class="pt-4 border-t border-slate-200 space-y-2.5">
                <div class="text-xs font-bold text-[#0B2D6B]">Manage Your QCU Listing</div>
                <div class="flex flex-wrap gap-2">
                  <button onclick="toggleListingStatus('${item.id}')" class="flex-1 px-4 py-2.5 rounded-xl bg-[#0B2D6B] hover:bg-blue-900 text-white text-xs font-bold transition-colors">
                    ${isSold ? 'Mark as Available Again' : (isService ? 'Mark as Booked' : 'Mark as Sold')}
                  </button>
                  <button onclick="deleteListing('${item.id}')" class="px-4 py-2.5 rounded-xl bg-red-50 hover:bg-red-100 text-[#C8102E] border border-red-200 text-xs font-bold transition-colors">
                    Delete Post
                  </button>
                </div>
              </div>
            ` : `
              <div class="pt-4 border-t border-slate-200">
                <form onsubmit="handleSendMessage(event, '${item.id}')" class="space-y-2.5">
                  <label class="block text-xs font-extrabold text-[#0B2D6B]">
                    Message ${escapeHtml(item.sellerName)} (${escapeHtml(item.campus)})
                  </label>
                  <div class="flex gap-2">
                    <input 
                      type="text" 
                      id="inquiry-input" 
                      required
                      value="${isService ? 'Hi! Are you available for this service on campus this week?' : 'Hi! Is this still available for meetup at QCU?'}"
                      class="flex-1 px-3.5 py-2.5 rounded-xl border border-slate-300 text-xs focus:outline-none focus:border-[#0B2D6B]"
                    />
                    <button type="submit" class="px-4 py-2.5 rounded-xl bg-[#C8102E] hover:bg-red-700 text-white text-xs font-bold flex items-center gap-1.5 shrink-0 transition-colors">
                      <i data-lucide="send" class="w-3.5 h-3.5 text-yellow-300"></i>
                      <span>Send</span>
                    </button>
                  </div>
                </form>
                <div id="chat-thread" class="mt-3 space-y-2 max-h-32 overflow-y-auto"></div>
              </div>
            `}
          </div>
        </div>
      `;

      modal.classList.remove('hidden');
      modal.classList.add('flex');
      document.body.style.overflow = 'hidden';
      lucide.createIcons();
    }

    function closeDetailModal() {
      const modal = document.getElementById('detail-modal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
      document.body.style.overflow = '';
      currentModalListingId = null;
    }

    function handleSendMessage(event, id) {
      event.preventDefault();
      const input = document.getElementById('inquiry-input');
      const thread = document.getElementById('chat-thread');
      const item = listings.find(l => l.id === id);
      const msg = input.value.trim();
      if (!msg || !item) return;

      // Append User Message
      const userBubble = document.createElement('div');
      userBubble.className = 'p-2.5 rounded-xl bg-[#0B2D6B] text-white text-xs ml-6';
      userBubble.innerHTML = `<span class="font-bold text-yellow-300 block text-[10px] mb-0.5">You (QCU Student)</span>${escapeHtml(msg)}`;
      thread.appendChild(userBubble);
      input.value = '';
      thread.scrollTop = thread.scrollHeight;

      showToast(`Message sent to ${item.sellerName}!`, 'success');

      // Simulated Campus Seller Reply
      setTimeout(() => {
        if (!document.getElementById('chat-thread')) return;
        const replyBubble = document.createElement('div');
        replyBubble.className = 'p-2.5 rounded-xl bg-slate-100 text-slate-800 text-xs mr-6 border border-slate-200';
        replyBubble.innerHTML = `<span class="font-bold text-[#C8102E] block text-[10px] mb-0.5">${escapeHtml(item.sellerName)}</span>Hey! Yes, still available. We can meet at ${escapeHtml(item.meetup)} (${escapeHtml(item.campus)}) between classes!`;
        thread.appendChild(replyBubble);
        thread.scrollTop = thread.scrollHeight;
      }, 900);
    }

    function toggleListingStatus(id) {
      const item = listings.find(l => l.id === id);
      if (!item) return;
      item.status = item.status === 'available' ? 'sold' : 'available';
      saveListingsToStorage();
      renderListings();
      openDetailModal(id);
      showToast(`Listing marked as ${item.status === 'available' ? 'Available' : 'Sold/Booked'}.`, 'info');
    }

    function deleteListing(id) {
      listings = listings.filter(l => l.id !== id);
      savedIds = savedIds.filter(sid => sid !== id);
      saveListingsToStorage();
      saveBookmarksToStorage();
      updateSavedBadge();
      closeDetailModal();
      renderListings();
      showToast('Your listing has been removed.', 'info');
    }

    // =========================================================================
    // 10. TOAST NOTIFICATIONS & SECURITY HELPERS
    // =========================================================================
    function showToast(message, type = 'info') {
      const container = document.getElementById('toast-container');
      const toast = document.createElement('div');
      const bgClass = type === 'success' ? 'bg-[#0B2D6B] border-b-2 border-yellow-400' : type === 'error' ? 'bg-[#C8102E]' : 'bg-slate-800';
      toast.className = `${bgClass} text-white text-xs font-bold px-4 py-3 rounded-xl shadow-lg flex items-center gap-2 pointer-events-auto animate-modal`;
      toast.innerHTML = `
        <i data-lucide="${type === 'success' ? 'check-circle' : 'info'}" class="w-4 h-4 text-yellow-300 shrink-0"></i>
        <span>${escapeHtml(message)}</span>
      `;
      container.appendChild(toast);
      lucide.createIcons();

      setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateY(6px)';
        toast.style.transition = 'all 0.2s ease';
        setTimeout(() => toast.remove(), 220);
      }, 3000);
    }

    function escapeHtml(str) {
      if (str === null || str === undefined) return '';
      return String(str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;');
    }

    // Close modals on Escape key or backdrop click
    window.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        closePostModal();
        closeDetailModal();
      }
    });

    document.getElementById('post-modal').addEventListener('click', (e) => {
      if (e.target.id === 'post-modal') closePostModal();
    });

    document.getElementById('detail-modal').addEventListener('click', (e) => {
      if (e.target.id === 'detail-modal') closeDetailModal();
    });

    // Boot App
    window.addEventListener('DOMContentLoaded', initApp);
  </script>
</body>
</html>
