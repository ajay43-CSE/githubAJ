// GK Hospital website data: easy to edit later by changing department and doctor details here.
let departments = [
  {
    id: "cardiology",
    name: "Cardiology",
    icon: "❤",
    description: "Advanced cardiac diagnostics, preventive care, and heart health management.",
    doctorCount: 2
  },
  {
    id: "neurology",
    name: "Neurology",
    icon: "🧠",
    description: "Expert care for strokes, chronic nerve disorders, and neurological evaluation.",
    doctorCount: 2
  },
  {
    id: "orthopedics",
    name: "Orthopaedics",
    icon: "🦴",
    description: "Bone, joint, and musculoskeletal treatments with advanced rehabilitation plans.",
    doctorCount: 2
  },
  {
    id: "pediatrics",
    name: "Paediatrics",
    icon: "👶",
    description: "Family-centered child healthcare covering prevention, treatment, and wellness.",
    doctorCount: 2
  },
  {
    id: "dermatology",
    name: "Dermatology",
    icon: "✨",
    description: "Skin, hair, and cosmetic dermatology care for every age group.",
    doctorCount: 2
  },
  {
    id: "gynecology",
    name: "Gynaecology",
    icon: "🩺",
    description: "Women's healthcare, prenatal support, and reproductive health management.",
    doctorCount: 2
  },
  {
    id: "gastroenterology",
    name: "Gastroenterology",
    icon: "🥗",
    description: "Digestive health services covering GI disorders, endoscopy, and treatment planning.",
    doctorCount: 2
  },
  {
    id: "urology",
    name: "Urology",
    icon: "💧",
    description: "Urinary and reproductive system care with modern diagnostic and surgical care.",
    doctorCount: 2
  },
  {
    id: "endocrinology",
    name: "Endocrinology",
    icon: "🧬",
    description: "Hormonal health management for diabetes, thyroid, and metabolic disorders.",
    doctorCount: 2
  },
  {
    id: "pulmonology",
    name: "Pulmonology",
    icon: "🫁",
    description: "Respiratory medicine for asthma, lung disease, and sleep-related issues.",
    doctorCount: 2
  },
  {
    id: "ophthalmology",
    name: "Ophthalmology",
    icon: "👁️",
    description: "Vision correction, retinal care, and eye disease management.",
    doctorCount: 2
  },
  {
    id: "ent",
    name: "ENT",
    icon: "👂",
    description: "Ear, nose, and throat care with specialist consultations and surgical support.",
    doctorCount: 2
  },
  {
    id: "general-medicine",
    name: "General Medicine",
    icon: "✚",
    description: "Comprehensive adult health, preventive screening, and diagnosis for everyday concerns.",
    doctorCount: 1
  },
  {
    id: "nephrology",
    name: "Nephrology",
    icon: "♧",
    description: "Specialist care for kidney health, blood pressure, and renal conditions.",
    doctorCount: 1
  },
  {
    id: "dentistry",
    name: "Dentistry",
    icon: "◉",
    description: "Preventive and restorative dental care for healthy, confident smiles.",
    doctorCount: 1
  },
  {
    id: "emergency-medicine",
    name: "Emergency Medicine",
    icon: "✚",
    description: "Urgent assessment and emergency treatment, available around the clock.",
    doctorCount: 1
  }
];

let doctors = [
  {
    id: 1,
    name: "Dr. Nisha Rao",
    departmentId: "cardiology",
    specialty: "Interventional Cardiology",
    experience: "14 years",
    education: "MD, DM Cardiology",
    availability: "Mon, Wed, Fri",
    bio: "Dr. Rao specializes in advanced cardiac interventions and preventive heart care for adults and older patients.",
    image: "https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=900&q=80",
    consultation: "Heart rhythm disorders and coronary evaluation",
    location: "Cardiology Tower, Floor 3"
  },
  {
    id: 2,
    name: "Dr. Arjun Malhotra",
    departmentId: "cardiology",
    specialty: "Cardiac Electrophysiology",
    experience: "11 years",
    education: "MBBS, DM Cardiology",
    availability: "Tue, Thu, Sat",
    bio: "Dr. Malhotra manages heart rhythm disorders, arrhythmias, and advanced electrophysiology care.",
    image: "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?auto=format&fit=crop&w=900&q=80",
    consultation: "Arrhythmia care and heart rhythm monitoring",
    location: "Cardiology Tower, Floor 3"
  },
  {
    id: 3,
    name: "Dr. Kavya Sen",
    departmentId: "neurology",
    specialty: "Neurology",
    experience: "12 years",
    education: "MBBS, MD Neurology",
    availability: "Mon, Tue, Thu",
    bio: "Dr. Sen treats migraines, nerve disorders, and neurodegenerative diseases with comprehensive evaluation.",
    image: "https://images.unsplash.com/photo-1594824476967-48c8b964273f?auto=format&fit=crop&w=900&q=80",
    consultation: "Migraine and neurological diagnostics",
    location: "Neurology Wing, Floor 4"
  },
  {
    id: 4,
    name: "Dr. Rohan Iyer",
    departmentId: "neurology",
    specialty: "Neurocritical Care",
    experience: "15 years",
    education: "MD, DM Neurocritical Care",
    availability: "Wed, Fri, Sat",
    bio: "Dr. Iyer focuses on acute neurological emergencies, stroke recovery, and post-critical rehabilitation planning.",
    image: "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=900&q=80",
    consultation: "Stroke care and post-stroke recovery",
    location: "Neuro ICU, Floor 4"
  },
  {
    id: 5,
    name: "Dr. Mehul Sethi",
    departmentId: "orthopedics",
    specialty: "Joint Replacement",
    experience: "13 years",
    education: "MS Orthopaedics",
    availability: "Mon, Thu, Sat",
    bio: "Dr. Sethi treats complex musculoskeletal disorders and performs advanced joint replacement procedures.",
    image: "https://images.unsplash.com/photo-1537368910025-700350fe46c7?auto=format&fit=crop&w=900&q=80",
    consultation: "Knee and hip joint preservation",
    location: "Orthopedic Center, Floor 2"
  },
  {
    id: 6,
    name: "Dr. Aditi Shah",
    departmentId: "orthopedics",
    specialty: "Sports Medicine",
    experience: "9 years",
    education: "MBBS, MS Orthopaedics",
    availability: "Tue, Wed, Fri",
    bio: "Dr. Shah focuses on sports injuries, tendon rehabilitation, and minimally invasive orthopedic recovery plans.",
    image: "https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=900&q=80",
    consultation: "Athletic injury treatment and rehab",
    location: "Orthopedic Center, Floor 2"
  },
  {
    id: 7,
    name: "Dr. Priya Menon",
    departmentId: "pediatrics",
    specialty: "Pediatric Care",
    experience: "10 years",
    education: "MBBS, MD Pediatrics",
    availability: "Mon, Wed, Fri",
    bio: "Dr. Menon provides pediatric wellness, immunization support, and comprehensive family-centered child care.",
    image: "https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=900&q=80",
    consultation: "Child health checkups and immunization",
    location: "Pediatric Unit, Floor 5"
  },
  {
    id: 8,
    name: "Dr. Varun Nair",
    departmentId: "pediatrics",
    specialty: "Neonatology",
    experience: "12 years",
    education: "MD Pediatrics, Fellowship Neonatology",
    availability: "Tue, Thu, Sat",
    bio: "Dr. Nair specializes in newborn care, neonatal monitoring, and critical pediatric support.",
    image: "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?auto=format&fit=crop&w=900&q=80",
    consultation: "Neonatal and newborn care",
    location: "Pediatric Unit, Floor 5"
  },
  {
    id: 9,
    name: "Dr. Tanvi Joshi",
    departmentId: "dermatology",
    specialty: "Dermatology",
    experience: "8 years",
    education: "MD Dermatology",
    availability: "Mon, Thu, Fri",
    bio: "Dr. Joshi treats acne, eczema, allergy-driven skin conditions, and cosmetic dermatology concerns.",
    image: "https://images.unsplash.com/photo-1594824476967-48c8b964273f?auto=format&fit=crop&w=900&q=80",
    consultation: "Skin and hair health management",
    location: "Dermatology Suites, Floor 1"
  },
  {
    id: 10,
    name: "Dr. Hitesh Markan",
    departmentId: "dermatology",
    specialty: "Cosmetic Dermatology",
    experience: "10 years",
    education: "MBBS, MD Dermatology",
    availability: "Tue, Wed, Sat",
    bio: "Dr. Markan offers personalized cosmetic consultation and treatment for pigmentation, texture, and scar concerns.",
    image: "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=900&q=80",
    consultation: "Aesthetic skin care and treatment plans",
    location: "Dermatology Suites, Floor 1"
  },
  {
    id: 11,
    name: "Dr. Sneha Kapoor",
    departmentId: "gynecology",
    specialty: "Women's Health",
    experience: "13 years",
    education: "MBBS, MS Obstetrics & Gynecology",
    availability: "Mon, Tue, Fri",
    bio: "Dr. Kapoor supports preventive screening, prenatal care, and comprehensive female health services.",
    image: "https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=900&q=80",
    consultation: "Women’s health and prenatal assessment",
    location: "Women’s Health Center, Floor 3"
  },
  {
    id: 12,
    name: "Dr. Neelam Desai",
    departmentId: "gynecology",
    specialty: "Reproductive Medicine",
    experience: "11 years",
    education: "MBBS, DGO, Fellowship Reproductive Care",
    availability: "Wed, Thu, Sat",
    bio: "Dr. Desai provides fertility guidance, reproductive health planning, and individualized care pathways.",
    image: "https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=900&q=80",
    consultation: "Fertility and reproductive counseling",
    location: "Women’s Health Center, Floor 3"
  },
  {
    id: 13,
    name: "Dr. Aman Kothari",
    departmentId: "gastroenterology",
    specialty: "GI Endoscopy",
    experience: "12 years",
    education: "MD Gastroenterology",
    availability: "Mon, Thu, Sat",
    bio: "Dr. Kothari manages digestive disorders with evidence-led diagnosis and minimally invasive endoscopic care.",
    image: "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?auto=format&fit=crop&w=900&q=80",
    consultation: "Digestive health and endoscopy planning",
    location: "GI Care Center, Floor 4"
  },
  {
    id: 14,
    name: "Dr. Pooja Rawat",
    departmentId: "gastroenterology",
    specialty: "Hepatology",
    experience: "10 years",
    education: "MBBS, DM Gastroenterology",
    availability: "Tue, Wed, Fri",
    bio: "Dr. Rawat treats liver diseases, gut issues, and chronic digestive conditions with individualized care.",
    image: "https://images.unsplash.com/photo-1594824476967-48c8b964273f?auto=format&fit=crop&w=900&q=80",
    consultation: "Liver disease and GI condition management",
    location: "GI Care Center, Floor 4"
  },
  {
    id: 15,
    name: "Dr. Yash Bansal",
    departmentId: "urology",
    specialty: "Urology",
    experience: "14 years",
    education: "MBBS, MS Urology",
    availability: "Mon, Wed, Fri",
    bio: "Dr. Bansal provides expert care for urinary tract disorders and minimally invasive urological interventions.",
    image: "https://images.unsplash.com/photo-1537368910025-700350fe46c7?auto=format&fit=crop&w=900&q=80",
    consultation: "Stone disease and urinary health",
    location: "Urology Suite, Floor 2"
  },
  {
    id: 16,
    name: "Dr. Riya Khanna",
    departmentId: "urology",
    specialty: "Andrology",
    experience: "9 years",
    education: "MBBS, MS Urology",
    availability: "Tue, Thu, Sat",
    bio: "Dr. Khanna focuses on urinary health, male fertility concerns, and advanced diagnostic pathways.",
    image: "https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=900&q=80",
    consultation: "Male reproductive and urinary concerns",
    location: "Urology Suite, Floor 2"
  },
  {
    id: 17,
    name: "Dr. Amrita Nanda",
    departmentId: "endocrinology",
    specialty: "Diabetes Care",
    experience: "12 years",
    education: "MBBS, MD Endocrinology",
    availability: "Mon, Thu, Sat",
    bio: "Dr. Nanda manages diabetes, thyroid disorders, metabolic syndromes, and hormonal balance optimization.",
    image: "https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=900&q=80",
    consultation: "Diabetes and metabolic health",
    location: "Endocrine Clinic, Floor 5"
  },
  {
    id: 18,
    name: "Dr. Sandeep Verma",
    departmentId: "endocrinology",
    specialty: "Thyroid and Hormonal Disorders",
    experience: "11 years",
    education: "MD, DM Endocrinology",
    availability: "Tue, Wed, Fri",
    bio: "Dr. Verma leads evaluation and treatment planning for thyroid imbalance and endocrine system disorders.",
    image: "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?auto=format&fit=crop&w=900&q=80",
    consultation: "Thyroid imbalance and hormonal treatment",
    location: "Endocrine Clinic, Floor 5"
  },
  {
    id: 19,
    name: "Dr. Karan Khurana",
    departmentId: "pulmonology",
    specialty: "Respiratory Medicine",
    experience: "10 years",
    education: "MBBS, MD Pulmonology",
    availability: "Mon, Tue, Fri",
    bio: "Dr. Khurana treats asthma, lung infections, and chronic respiratory conditions with tailored disease plans.",
    image: "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=900&q=80",
    consultation: "Asthma and respiratory health",
    location: "Lung Care Center, Floor 4"
  },
  {
    id: 20,
    name: "Dr. Shreya Dutta",
    departmentId: "pulmonology",
    specialty: "Sleep Medicine",
    experience: "8 years",
    education: "MD Pulmonology, Fellowship Sleep Medicine",
    availability: "Wed, Thu, Sat",
    bio: "Dr. Dutta focuses on chronic cough, sleep apnea, and sleep-related airway disorders.",
    image: "https://images.unsplash.com/photo-1594824476967-48c8b964273f?auto=format&fit=crop&w=900&q=80",
    consultation: "Sleep apnea and respiratory evaluation",
    location: "Lung Care Center, Floor 4"
  },
  {
    id: 21,
    name: "Dr. Isha Gupta",
    departmentId: "ophthalmology",
    specialty: "Cataract and Retina",
    experience: "12 years",
    education: "MBBS, MS Ophthalmology",
    availability: "Mon, Wed, Fri",
    bio: "Dr. Gupta evaluates eye disorders and offers advanced vision-preserving interventions and surgery planning.",
    image: "https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=900&q=80",
    consultation: "Vision complaints and retinal care",
    location: "Eye Care Center, Floor 1"
  },
  {
    id: 22,
    name: "Dr. Siddharth Das",
    departmentId: "ophthalmology",
    specialty: "Cornea and Contact Lenses",
    experience: "9 years",
    education: "MBBS, MS Ophthalmology",
    availability: "Tue, Thu, Sat",
    bio: "Dr. Das manages corneal disorders, refractive care, and eye health optimization with personalized treatment.",
    image: "https://images.unsplash.com/photo-1537368910025-700350fe46c7?auto=format&fit=crop&w=900&q=80",
    consultation: "Corneal and visual health support",
    location: "Eye Care Center, Floor 1"
  },
  {
    id: 23,
    name: "Dr. S. Rahul Kumar",
    departmentId: "ent",
    specialty: "ENT Surgery",
    experience: "15 years",
    education: "MBBS, MS ENT",
    availability: "Mon, Thu, Fri",
    bio: "Dr. Kumar manages ear, nose, and throat disorders including sinus problems, hearing issues, and ENT surgery.",
    image: "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=900&q=80",
    consultation: "Hearing, sinus, and throat conditions",
    location: "ENT Center, Floor 1"
  },
  {
    id: 24,
    name: "Dr. Ananya Bose",
    departmentId: "ent",
    specialty: "Audiology and Allergy",
    experience: "8 years",
    education: "MBBS, DLO, ENT Fellowship",
    availability: "Tue, Wed, Sat",
    bio: "Dr. Bose focuses on allergy management, hearing disorders, and ENT diagnosis with patient-specific care plans.",
    image: "https://images.unsplash.com/photo-1594824476967-48c8b964273f?auto=format&fit=crop&w=900&q=80",
    consultation: "Hearing and allergy consultations",
    location: "ENT Center, Floor 1"
  },
  {
    id: 25,
    name: "Dr. Anil Menon",
    departmentId: "general-medicine",
    specialty: "Internal Medicine",
    experience: "16 years",
    education: "MBBS, MD General Medicine",
    availability: "Mon, Tue, Thu, Sat",
    bio: "Dr. Menon offers preventive health reviews and evidence-led care for common and complex adult conditions.",
    image: "https://images.unsplash.com/photo-1622253692010-333f2da6031d?auto=format&fit=crop&w=900&q=80",
    consultation: "Preventive health and adult medicine",
    location: "General Medicine Clinic, Floor 2"
  },
  {
    id: 26,
    name: "Dr. Kavita Nair",
    departmentId: "nephrology",
    specialty: "Nephrology",
    experience: "12 years",
    education: "MBBS, MD, DM Nephrology",
    availability: "Mon, Wed, Fri",
    bio: "Dr. Nair supports patients with kidney conditions through careful evaluation and individual treatment plans.",
    image: "https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=900&q=80",
    consultation: "Kidney health and renal care",
    location: "Renal Care Unit, Floor 3"
  },
  {
    id: 27,
    name: "Dr. Ritesh Anand",
    departmentId: "dentistry",
    specialty: "Restorative Dentistry",
    experience: "10 years",
    education: "BDS, MDS",
    availability: "Tue, Wed, Fri, Sat",
    bio: "Dr. Anand provides preventive, restorative, and family dental care with a focus on patient comfort.",
    image: "https://images.unsplash.com/photo-1622253692010-333f2da6031d?auto=format&fit=crop&w=900&q=80",
    consultation: "Dental health and restorative care",
    location: "Dental Clinic, Floor 1"
  },
  {
    id: 28,
    name: "Dr. Farah Siddiqui",
    departmentId: "emergency-medicine",
    specialty: "Emergency Medicine",
    experience: "13 years",
    education: "MBBS, MD Emergency Medicine",
    availability: "24/7 Emergency Department",
    bio: "Dr. Siddiqui leads urgent assessment and stabilization with a calm, patient-first approach.",
    image: "https://images.unsplash.com/photo-1594824476967-48c8b964273f?auto=format&fit=crop&w=900&q=80",
    consultation: "Urgent and emergency medical care",
    location: "Emergency Department, Ground Floor"
  }
];

const departmentGrid = document.getElementById("departmentGrid");
const doctorGrid = document.getElementById("doctorGrid");
const doctorProfile = document.getElementById("doctorProfile");
const departmentFilter = document.getElementById("departmentFilter");
const doctorSearch = document.getElementById("doctorSearch");
const appointmentDepartment = document.getElementById("appointmentDepartment");
const appointmentDoctor = document.getElementById("appointmentDoctor");
const formMessage = document.getElementById("formMessage");
const contactMessage = document.getElementById("contactMessage");
const backToTop = document.getElementById("backToTop");
const navToggle = document.querySelector(".nav-toggle");
const mainNav = document.querySelector(".main-nav");

document.addEventListener("error", (event) => {
  const image = event.target;
  if (!(image instanceof HTMLImageElement) || image.dataset.fallbackApplied) return;
  image.dataset.fallbackApplied = "true";
  image.alt = "Image unavailable";
  image.src = "image-fallback.svg";
}, true);

let selectedDoctorId = null;
let doctorProfileRequestId = 0;

function getDepartmentById(id) {
  return departments.find((department) => department.id === id);
}

function isDoctorActive(doctor) {
  return doctor.isActive !== false;
}

function isDoctorAvailableForAppointments(doctor) {
  return isDoctorActive(doctor) && doctor.appointmentAvailability !== false;
}

function renderDepartments() {
  if (!departmentGrid) return;
  const limit = Number(departmentGrid.dataset.limit);
  const visibleDepartments = limit ? departments.slice(0, limit) : departments;
  departmentGrid.innerHTML = visibleDepartments
    .map(
      (department) => `
        <article class="department-card" tabindex="0">
          <div class="department-icon" aria-hidden="true">${department.icon}</div>
          <h3>${escapeHtml(department.name)}</h3>
          <p>${escapeHtml(department.description)}</p>
          <div class="department-meta"><span>Specialists</span><strong>${doctors.filter((doctor) => doctor.departmentId === department.id && isDoctorActive(doctor)).length}</strong></div>
          <div class="department-links">
            <a href="doctors.html?department=${encodeURIComponent(department.id)}">View Doctors</a>
            <a href="appointment.html?department=${encodeURIComponent(department.id)}">Book Appointment</a>
          </div>
        </article>
      `
    )
    .join("");
}

function renderDepartmentFilter() {
  if (!departmentFilter && !appointmentDepartment) return;
  const depOptions = [
    '<option value="all">All Departments</option>',
    ...departments.map((department) => `<option value="${escapeHtml(department.id)}">${escapeHtml(department.name)}</option>`)
  ];

  if (departmentFilter) departmentFilter.innerHTML = depOptions.join("");

  if (appointmentDepartment) appointmentDepartment.innerHTML = [
    '<option value="">Select Department</option>',
    ...departments.map((department) => `<option value="${escapeHtml(department.id)}">${escapeHtml(department.name)}</option>`)
  ].join("");

  if (appointmentDepartment) appointmentDepartment.value = "";
  if (appointmentDoctor) appointmentDoctor.innerHTML = '<option value="">Select Doctor</option>';
}

function renderContactDepartmentOptions() {
  const contactDepartment = document.getElementById("contactDepartment");
  if (!contactDepartment) return;
  const selectedDepartment = contactDepartment.value;
  contactDepartment.innerHTML = [
    '<option value="">Select a department</option>',
    ...departments.map((department) =>
      `<option value="${escapeHtml(department.id)}">${escapeHtml(department.name)}</option>`
    )
  ].join("");
  if (departments.some((department) => department.id === selectedDepartment)) {
    contactDepartment.value = selectedDepartment;
  }
}

function renderDoctors(filterDepartment = "all", searchTerm = "") {
  if (!doctorGrid) return;
  const filteredDoctors = doctors.filter((doctor) => {
    if (!isDoctorActive(doctor)) return false;
    const deptMatch = filterDepartment === "all" || doctor.departmentId === filterDepartment;
    const department = getDepartmentById(doctor.departmentId);
    const text = `${doctor.name} ${doctor.specialty} ${department ? department.name : ""}`.toLowerCase();
    const searchMatch = text.includes(searchTerm.trim().toLowerCase());
    return deptMatch && searchMatch;
  });

  if (!filteredDoctors.length) {
    doctorGrid.innerHTML = `
      <div class="empty-state" style="grid-column: 1 / -1; background: rgba(18, 18, 18, 0.02); border: 1px solid var(--border); border-radius: 22px; padding: 2rem; text-align: center; color: var(--text-soft);">
        No doctors match your current search or department filter.
      </div>
    `;
    return;
  }

  const limit = Number(doctorGrid.dataset.limit);
  const visibleDoctors = limit ? filteredDoctors.slice(0, limit) : filteredDoctors;
  doctorGrid.innerHTML = visibleDoctors
    .map(
      (doctor) => `
        <article class="doctor-card">
          <img src="${escapeHtml(doctor.image || "image-fallback.svg")}" alt="Illustrative stock portrait for ${escapeHtml(doctor.name)}" width="900" height="1125" loading="lazy" decoding="async" />
          <div class="doctor-body">
            <div class="top-row">
              <h3>${escapeHtml(doctor.name)}</h3>
              <span class="tag">${escapeHtml(getDepartmentById(doctor.departmentId)?.name || "Specialist")}</span>
            </div>
            <div class="doctor-specialty">${escapeHtml(doctor.specialty)}</div>
            <div class="doctor-meta">
              <span>${escapeHtml(doctor.experience)}</span>
              <span>${escapeHtml(doctor.availability)}</span>
              ${doctor.consultationFee !== undefined && doctor.consultationFee !== "" ? `<span>Consultation fee: ${escapeHtml(doctor.consultationFee)}</span>` : ""}
              ${doctor.branch ? `<span>${escapeHtml(doctor.branch)}</span>` : ""}
            </div>
            <div class="doctor-actions">
              <button type="button" class="btn btn-secondary" data-profile-id="${escapeHtml(doctor.id)}">View Profile</button>
              <button type="button" class="btn btn-primary" data-book-doctor="${doctor.id}" ${isDoctorAvailableForAppointments(doctor) ? "" : "disabled"}>${isDoctorAvailableForAppointments(doctor) ? "Book Visit" : "Unavailable"}</button>
            </div>
          </div>
        </article>
      `
    )
    .join("");

  doctorGrid.querySelectorAll("[data-profile-id]").forEach((button) => {
    button.addEventListener("click", () => showDoctorProfile(button.dataset.profileId, true));
  });

  doctorGrid.querySelectorAll("[data-book-doctor]").forEach((button) => {
    button.addEventListener("click", () => {
      const doctorId = Number(button.dataset.bookDoctor);
      const doctor = doctors.find((item) => item.id === doctorId);
      if (!doctor) return;
      openAppointmentForDoctor(doctor);
    });
  });
}

async function showDoctorProfile(doctorId, scrollToProfile = false) {
  if (!doctorProfile) return;
  const requestedId = String(doctorId ?? "");
  if (!requestedId) return;
  const requestId = ++doctorProfileRequestId;
  doctorProfile.setAttribute("aria-busy", "true");
  doctorProfile.innerHTML = '<p class="profile-loading" role="status">Loading doctor profile...</p>';

  try {
    const response = await fetch("/api/catalog");
    const catalog = await readJsonResponse(response);
    if (!response.ok) {
      throw new ApiResponseError(response.status, catalog.message || catalog.error || "Unable to load doctor profiles.");
    }
    if (!Array.isArray(catalog.doctors)) {
      throw new Error("The doctor profile response is incomplete.");
    }
    const doctor = catalog.doctors.find((item) => String(item.id) === requestedId);
    if (!doctor || !isDoctorActive(doctor)) {
      throw new Error("This doctor profile is not available.");
    }
    if (requestId !== doctorProfileRequestId) return;

    selectedDoctorId = doctor.id;
    const department = Array.isArray(catalog.departments)
      ? catalog.departments.find((item) => String(item.id) === String(doctor.departmentId))
      : null;
    const appointmentStatus = typeof doctor.appointmentAvailability === "boolean"
      ? doctor.appointmentAvailability ? "Available for appointments" : "Unavailable for appointments"
      : "Not specified";
    doctorProfile.innerHTML = `
      <button type="button" class="btn btn-secondary profile-back" data-back-to-doctors>Back to doctor list</button>
      <div class="profile-layout">
        <img src="${escapeHtml(doctor.image || "image-fallback.svg")}" alt="Profile image for ${escapeHtml(doctor.name)}" width="900" height="1125" loading="lazy" decoding="async" />
        <div class="profile-content">
          <h3>${escapeHtml(doctor.name)}</h3>
          <span class="role">${escapeHtml(doctor.specialty || "Specialist")} • ${escapeHtml(department ? department.name : "Department not specified")}</span>
          <div class="profile-detail-list">
            <div><span>Department</span><strong>${escapeHtml(department ? department.name : doctor.departmentId || "Not specified")}</strong></div>
            <div><span>Experience</span><strong>${escapeHtml(doctor.experience || "Not specified")}</strong></div>
            <div><span>Qualification</span><strong>${escapeHtml(doctor.education || "Not specified")}</strong></div>
            <div><span>Available days</span><strong>${escapeHtml(doctor.availability || "Not specified")}</strong></div>
            <div><span>Available timings</span><strong>${escapeHtml(doctor.consultationHours || "Not specified")}</strong></div>
            <div><span>Consultation fee</span><strong>${doctor.consultationFee !== undefined && doctor.consultationFee !== "" ? escapeHtml(doctor.consultationFee) : "Not specified"}</strong></div>
            <div><span>Languages</span><strong>${escapeHtml(doctor.languages || "Not specified")}</strong></div>
            <div><span>Hospital branch</span><strong>${escapeHtml(doctor.branch || doctor.location || "Not specified")}</strong></div>
            <div><span>Appointments</span><strong>${escapeHtml(appointmentStatus)}</strong></div>
            <div><span>Contact</span><strong>${doctor.contactPhone ? escapeHtml(doctor.contactPhone) : "Not specified"}</strong></div>
            <div class="profile-detail-wide"><span>Email</span><strong>${doctor.email ? `<a href="mailto:${escapeHtml(doctor.email)}">${escapeHtml(doctor.email)}</a>` : "Not specified"}</strong></div>
          </div>
          <section class="profile-description">
            <h4>Biography</h4>
            <p>${escapeHtml(doctor.bio || "No biography is available.")}</p>
            <h4>Consultation focus</h4>
            <p>${escapeHtml(doctor.consultation || "Not specified")}</p>
          </section>
          <div class="doctor-actions profile-actions">
            <button type="button" class="btn btn-primary" data-book-doctor="${escapeHtml(doctor.id)}" ${isDoctorAvailableForAppointments(doctor) ? "" : "disabled"}>${isDoctorAvailableForAppointments(doctor) ? "Book Appointment" : "Unavailable for appointments"}</button>
          </div>
        </div>
      </div>
    `;

    doctorProfile.querySelector("[data-book-doctor]").addEventListener("click", () => {
      openAppointmentForDoctor(doctor);
    });
    doctorProfile.querySelector("[data-back-to-doctors]").addEventListener("click", () => {
      doctorGrid.scrollIntoView({ behavior: "smooth", block: "start" });
    });
    if (scrollToProfile) {
      doctorProfile.closest(".profile").scrollIntoView({ behavior: "smooth", block: "start" });
    }
  } catch (error) {
    if (requestId !== doctorProfileRequestId) return;
    doctorProfile.innerHTML = `<p class="profile-error" role="alert">${escapeHtml(error.message || "Unable to load this doctor profile.")}</p>`;
    console.error("Unable to load doctor profile.", error);
  } finally {
    if (requestId === doctorProfileRequestId) {
      doctorProfile.removeAttribute("aria-busy");
    }
  }
}

function openAppointmentForDoctor(doctor) {
  const appointmentSection = document.getElementById("appointment");
  if (!appointmentSection || !appointmentDepartment) {
    window.location.href = `appointment.html?department=${encodeURIComponent(doctor.departmentId)}&doctor=${doctor.id}`;
    return;
  }
  appointmentDepartment.value = doctor.departmentId;
  updateDoctorDropdown(doctor.departmentId, doctor.id);
  appointmentSection.scrollIntoView({ behavior: "smooth", block: "start" });
}

function updateDoctorDropdown(departmentId, selectedId = "") {
  if (!appointmentDoctor) return;
  const deptDoctors = doctors.filter((doctor) =>
    doctor.departmentId === departmentId && isDoctorAvailableForAppointments(doctor)
  );

  appointmentDoctor.innerHTML = deptDoctors.length
    ? [
        '<option value="">Select Doctor</option>',
        ...deptDoctors.map(
          (doctor) => `<option value="${doctor.id}" ${selectedId && String(doctor.id) === String(selectedId) ? "selected" : ""}>${escapeHtml(doctor.name)}</option>`
        )
      ].join("")
    : '<option value="">No doctors available</option>';
}

function validateAppointmentForm(formData) {
  const requiredFields = {
    patientName: "Full name is required.",
    patientPhone: "Phone number is required.",
    patientEmail: "Email is required.",
    appointmentDepartment: "Please select a department.",
    appointmentDoctor: "Please select a doctor.",
    appointmentDate: "Please choose a preferred date.",
    appointmentTime: "Please choose a preferred time.",
    appointmentMessage: "Please provide a brief reason for your visit."
  };

  for (const [fieldName, message] of Object.entries(requiredFields)) {
    const field = document.getElementById(fieldName);
    if (!field || !field.value.trim()) {
      return { valid: false, message };
    }
  }

  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailPattern.test(formData.patientEmail.trim())) {
    return { valid: false, message: "Please enter a valid email address." };
  }

  const phonePattern = /^[0-9+\-()\s]{7,20}$/;
  if (!phonePattern.test(formData.patientPhone.trim())) {
    return { valid: false, message: "Please enter a valid phone number." };
  }

  if (new Date(`${formData.appointmentDate}T00:00:00`) < new Date(new Date().toDateString())) {
    return { valid: false, message: "Please choose today or a future date." };
  }

  const selectedDoctor = doctors.find((doctor) => String(doctor.id) === formData.appointmentDoctor);
  if (!selectedDoctor || selectedDoctor.departmentId !== formData.appointmentDepartment) {
    return { valid: false, message: "Please choose a doctor from the selected department." };
  }
  const appointmentWeekday = new Date(`${formData.appointmentDate}T00:00:00`).toLocaleDateString("en-US", { weekday: "short" });
  if (!/24\/7|daily/i.test(selectedDoctor.availability) && !selectedDoctor.availability.toLowerCase().includes(appointmentWeekday.toLowerCase())) {
    return { valid: false, message: `${selectedDoctor.name} is not available on that day. Please choose another date.` };
  }

  return { valid: true, message: "" };
}

function setFormMessage(element, message, type) {
  if (!element) return;
  element.textContent = message;
  element.classList.remove("success", "error");
  if (type) {
    element.classList.add(type);
  }
}

function bindAppointmentForm() {
  const appointmentForm = document.getElementById("appointmentForm");
  if (!appointmentForm || !appointmentDepartment || !appointmentDoctor) return;

  appointmentDepartment.addEventListener("change", (event) => {
    const selectedDepartment = event.target.value;
    if (!selectedDepartment) {
      appointmentDoctor.innerHTML = '<option value="">Select Doctor</option>';
      return;
    }
    updateDoctorDropdown(selectedDepartment);
  });

  appointmentForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const formData = Object.fromEntries(new FormData(appointmentForm).entries());
    const validation = validateAppointmentForm(formData);

    if (!validation.valid) {
      setFormMessage(formMessage, validation.message, "error");
      return;
    }

    const submitButton = appointmentForm.querySelector('[type="submit"]');
    submitButton.disabled = true;
    setFormMessage(formMessage, "Sending your appointment request…", "");
    try {
      const response = await fetch("/api/appointments", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          patientName: formData.patientName.trim(),
          patientPhone: formData.patientPhone.trim(),
          patientEmail: formData.patientEmail.trim(),
          department: formData.appointmentDepartment,
          doctorId: formData.appointmentDoctor,
          date: formData.appointmentDate,
          time: formData.appointmentTime,
          message: formData.appointmentMessage.trim()
        })
      });
      const result = await readJsonResponse(response);
      if (!response.ok) {
        throw new ApiResponseError(response.status, result.message || result.error || "");
      }
      setFormMessage(formMessage, "Thank you. Your appointment request has been received. Our team will contact you to confirm.", "success");
      appointmentForm.reset();
      appointmentDepartment.value = "";
      appointmentDoctor.innerHTML = '<option value="">Select Doctor</option>';
    } catch (error) {
      const message = error instanceof ApiResponseError
        ? friendlyApiError(error.status, error.message)
        : "Unable to connect to the hospital server. Please try again or call us.";
      setFormMessage(formMessage, message, "error");
    } finally {
      submitButton.disabled = false;
    }
  });
}

function bindContactForm() {
  const contactForm = document.getElementById("contactForm");
  if (!contactForm) return;

  let pendingSubmission = null;
  contactForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const name = document.getElementById("contactName").value.trim();
    const email = document.getElementById("contactEmail").value.trim();
    const mobile = document.getElementById("contactMobile").value.trim();
    const department = document.getElementById("contactDepartment").value;
    const subject = document.getElementById("contactSubject").value.trim();
    const message = document.getElementById("contactQuery").value.trim();

    if (!name || !email || !mobile || !department || !subject || !message) {
      setFormMessage(contactMessage, "Please complete all enquiry fields.", "error");
      return;
    }

    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailPattern.test(email)) {
      setFormMessage(contactMessage, "Please enter a valid email address.", "error");
      return;
    }
    const normalizedMobile = mobile.replace(/[\s()-]/g, "");
    if (!/^\+?[0-9]{7,15}$/.test(normalizedMobile)) {
      setFormMessage(contactMessage, "Please enter a valid mobile number.", "error");
      return;
    }
    if (!departments.some((item) => item.id === department)) {
      setFormMessage(contactMessage, "Please select a valid department.", "error");
      return;
    }
    if (name.length > 120 || email.length > 254 || mobile.length > 30 || subject.length > 160 || message.length > 5000) {
      setFormMessage(contactMessage, "One or more fields are too long.", "error");
      return;
    }

    const submitButton = contactForm.querySelector('[type="submit"]');
    const submissionData = { name, email, mobile, department, subject, message };
    if (!pendingSubmission || JSON.stringify(pendingSubmission.data) !== JSON.stringify(submissionData)) {
      const submissionId = window.crypto && window.crypto.randomUUID
        ? window.crypto.randomUUID()
        : `${Date.now()}-${Math.random().toString(36).slice(2)}`;
      pendingSubmission = { id: submissionId, data: submissionData };
    }
    submitButton.disabled = true;
    setFormMessage(contactMessage, "Sending your enquiry…", "");
    const controller = new AbortController();
    const timeoutId = window.setTimeout(() => controller.abort(), 15000);
    try {
      const response = await fetch("/api/contacts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        signal: controller.signal,
        body: JSON.stringify({ ...submissionData, submissionId: pendingSubmission.id })
      });
      const result = await readJsonResponse(response);
      if (!response.ok || result.success !== true) {
        throw new ApiResponseError(response.status, result.message || result.error || "");
      }
      const enquiryId = typeof result.enquiryId === "string"
        ? result.enquiryId
        : result.data && typeof result.data.enquiryId === "string"
          ? result.data.enquiryId
          : null;
      if (
        typeof result.message !== "string" ||
        !enquiryId
      ) {
        throw new ApiResponseError(response.status, "The server returned an incomplete response.");
      }
      setFormMessage(
        contactMessage,
        `${result.message} Reference: ${enquiryId}`,
        "success"
      );
      contactForm.reset();
      pendingSubmission = null;
    } catch (error) {
      const message = error instanceof Error && error.name === "AbortError"
        ? "The request timed out. Please try again."
        : error instanceof ApiResponseError
          ? friendlyApiError(error.status, error.message)
          : "Unable to connect to the hospital server. Check your connection and try again.";
      setFormMessage(contactMessage, message, "error");
    } finally {
      window.clearTimeout(timeoutId);
      submitButton.disabled = false;
    }
  });
}

function bindSearchAndFilters() {
  if (departmentFilter) departmentFilter.addEventListener("change", (event) => {
    renderDoctors(event.target.value, doctorSearch.value);
  });

  if (doctorSearch) doctorSearch.addEventListener("input", (event) => {
    renderDoctors(departmentFilter.value, event.target.value);
  });
}

function bindNavigation() {
  if (!navToggle || !mainNav) return;
  navToggle.addEventListener("click", () => {
    const isOpen = mainNav.classList.toggle("open");
    navToggle.setAttribute("aria-expanded", String(isOpen));
  });

  mainNav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      mainNav.classList.remove("open");
      navToggle.setAttribute("aria-expanded", "false");
    });
  });
}

function bindBackToTop() {
  if (!backToTop) return;
  window.addEventListener("scroll", () => {
    if (window.scrollY > 300) {
      backToTop.classList.add("visible");
    } else {
      backToTop.classList.remove("visible");
    }
  });

  backToTop.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, (character) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;"
  })[character]);
}

class ApiResponseError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

async function readJsonResponse(response) {
  const body = await response.text();
  if (!body.trim()) {
    throw new ApiResponseError(response.status, "The server returned an empty response.");
  }
  const contentType = response.headers.get("content-type") || "";
  if (!contentType.toLowerCase().includes("application/json")) {
    throw new ApiResponseError(
      response.status,
      "The enquiry server is unavailable. Open the site through the Flask server on port 5000."
    );
  }
  let result;
  try {
    result = JSON.parse(body);
  } catch {
    throw new ApiResponseError(response.status, "The server returned an invalid response.");
  }
  if (!result || typeof result !== "object" || Array.isArray(result)) {
    throw new ApiResponseError(response.status, "The server returned an invalid response.");
  }
  return result;
}

function friendlyApiError(status, detail) {
  if (status === 400 || status === 422) return detail || "Please check your enquiry details and try again.";
  if (status === 401) return "We couldn't verify your request. Please refresh and try again.";
  if (status === 404) return "The enquiry service is unavailable. Please call the hospital for help.";
  if (status === 409) return detail || "This enquiry has already been submitted.";
  if (status === 429) return detail || "Too many attempts. Please wait before trying again.";
  if (status >= 500) return "We couldn't save your enquiry just now. Please try again later.";
  return detail || "Unable to submit your enquiry. Please try again.";
}

async function loadHospitalInformation() {
  const address = document.getElementById("hospitalAddress");
  const phone = document.getElementById("hospitalPhone");
  const email = document.getElementById("hospitalEmail");
  const hours = document.getElementById("hospitalHours");
  const brandNames = document.querySelectorAll(".brand-text strong");
  if (!address && !phone && !email && !hours && !brandNames.length) return;
  try {
    const response = await fetch("/api/hospital");
    const result = await readJsonResponse(response);
    if (!response.ok) {
      throw new ApiResponseError(response.status, result.message || result.error || "");
    }
    const hospital = result.hospital;
    if (address) address.textContent = hospital.address;
    if (phone) {
      phone.textContent = hospital.phone;
      phone.href = `tel:${hospital.phone.replace(/[^\d+]/g, "")}`;
    }
    if (email) {
      email.textContent = hospital.email;
      email.href = `mailto:${hospital.email}`;
    }
    if (hours) hours.textContent = hospital.hours;
    brandNames.forEach((brand) => { brand.textContent = hospital.name; });
    document.querySelectorAll(".brand-text small").forEach((tagline) => {
      tagline.textContent = hospital.tagline;
    });
    document.querySelectorAll("[data-hospital-phone]").forEach((link) => {
      link.href = `tel:${hospital.phone.replace(/[^\d+]/g, "")}`;
      link.textContent = `${link.dataset.hospitalPhone}${hospital.phone}`;
    });
    const map = document.getElementById("hospitalMap");
    if (map) map.src = `https://maps.google.com/maps?q=${encodeURIComponent(hospital.address)}&z=13&output=embed`;
  } catch (error) {
    console.error("Unable to load hospital information:", error);
  }
}

function normalizeDoctorImages() {
  const portraitIds = new Set(Array.from({ length: 31 }, (_, index) => index + 1));
  doctors.forEach((doctor) => {
    if (
      portraitIds.has(doctor.id)
      && (!doctor.image || doctor.image.startsWith("https://randomuser.me/"))
    ) {
      doctor.image = `/doctor-portraits/doctor-${doctor.id}.jpg`;
    }
  });
}

async function initializeApp() {
  try {
    const response = await fetch("/api/catalog");
    const catalog = await readJsonResponse(response);
    if (!response.ok) {
      throw new ApiResponseError(response.status, catalog.message || catalog.error || "");
    }
    if (Array.isArray(catalog.departments) && Array.isArray(catalog.doctors)) {
      departments = catalog.departments;
      doctors = catalog.doctors;
    }
  } catch (error) {
    console.error("Using the built-in GK Hospital sample catalog:", error);
  }
  normalizeDoctorImages();
  selectedDoctorId = doctors.find(isDoctorActive)?.id ?? null;

  renderDepartments();
  document.querySelectorAll("[data-department-count]").forEach((element) => {
    const format = element.dataset.departmentCount;
    element.textContent = format
      ? format.replace("{count}", departments.length)
      : `Experienced specialists across ${departments.length} departments`;
  });
  renderDepartmentFilter();
  renderContactDepartmentOptions();
  renderDoctors();
  showDoctorProfile(selectedDoctorId);
  bindSearchAndFilters();
  bindAppointmentForm();
  bindContactForm();
  bindNavigation();
  bindBackToTop();
  await loadHospitalInformation();
  const departmentFromUrl = new URLSearchParams(window.location.search).get("department");
  if (departmentFromUrl && appointmentDepartment) {
    appointmentDepartment.value = departmentFromUrl;
    const doctorFromUrl = new URLSearchParams(window.location.search).get("doctor");
    updateDoctorDropdown(departmentFromUrl, doctorFromUrl || "");
  }
  if (departmentFromUrl && departmentFilter) {
    departmentFilter.value = departmentFromUrl;
    renderDoctors(departmentFromUrl, doctorSearch ? doctorSearch.value : "");
  }
  const dateInput = document.getElementById("appointmentDate");
  if (dateInput) {
    const today = new Date();
    today.setMinutes(today.getMinutes() - today.getTimezoneOffset());
    dateInput.min = today.toISOString().slice(0, 10);
  }
}

initializeApp();
