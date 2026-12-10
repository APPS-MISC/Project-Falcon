"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import backboneManifest from "./enterprise-backbone.json";

type DocumentGroup =
  | "Foundation & governance"
  | "Enterprise architecture"
  | "Mobilisation & data"
  | "UAE intelligence";

type DocumentAsset = {
  id: string;
  title: string;
  group: DocumentGroup;
  issue: string;
  purpose: string;
  file: string;
  status?: string;
  latest?: boolean;
};

type BackboneStatus = "Populated" | "Active build" | "Planned" | "Internal";

type BackboneNode = {
  id: string;
  label: string;
  path: string;
  status: BackboneStatus;
  phase: string;
  workstream: string;
  description: string;
  children?: BackboneNode[];
};

type BackboneManifest = {
  snapshot: {
    label: string;
    date: string;
    commit: string;
    sourceUrl: string;
  };
  nodes: BackboneNode[];
};

const backbone = backboneManifest as BackboneManifest;

function flattenBackbone(nodes: BackboneNode[]): BackboneNode[] {
  return nodes.flatMap((node) => [node, ...(node.children ? flattenBackbone(node.children) : [])]);
}

const allBackboneNodes = flattenBackbone(backbone.nodes);
const expandableBackboneIds = allBackboneNodes.filter((node) => node.children?.length).map((node) => node.id);

const pdfBase =
  "https://github.com/APPS-MISC/Project-Falcon/blob/main/13_Publications/PDF";
const pdfEmbedBase =
  "/Project-Falcon/13_Publications/PDF";

const documents: DocumentAsset[] = [
  {
    id: "PF-GLB-GOV-MDR-0001",
    title: "Master Document Register & Programme Governance Manual",
    group: "Foundation & governance",
    issue: "Rev 0",
    purpose: "Document control, approvals, repositories and decision governance.",
    file: "PF-GLB-GOV-MDR-0001_Master_Document_Register_Programme_Governance_Manual_Rev0.pdf",
  },
  {
    id: "PF-GLB-GOV-MDR-0002",
    title: "Gate F0 Foundation Closure Package",
    group: "Foundation & governance",
    issue: "Rev 0",
    purpose: "Controlled evidence that the programme foundation is ready to operate.",
    file: "PF-GLB-GOV-MDR-0002_Gate_F0_Foundation_Closure_Package_Rev0.pdf",
  },
  {
    id: "PF-GLB-EA-PWBS-0001",
    title: "Programme Work Breakdown Structure",
    group: "Foundation & governance",
    issue: "Rev 0",
    purpose: "Phases, work packages, dependencies and gate logic.",
    file: "PF-GLB-EA-PWBS-0001_Programme_Work_Breakdown_Structure_Rev0.pdf",
  },
  {
    id: "PF-GLB-EA-EOM-0001",
    title: "Enterprise Ontology Manual",
    group: "Enterprise architecture",
    issue: "Rev 0",
    purpose: "Shared enterprise concepts, meanings and relationships.",
    file: "PF-GLB-EA-EOM-0001_Enterprise_Ontology_Manual_Rev0.pdf",
  },
  {
    id: "PF-GLB-EA-EKAM-0001",
    title: "Enterprise Knowledge Architecture Manual",
    group: "Enterprise architecture",
    issue: "Rev 0",
    purpose: "How knowledge is structured, governed, reused and improved.",
    file: "PF-GLB-EA-EKAM-0001_Enterprise_Knowledge_Architecture_Manual_Rev0.pdf",
  },
  {
    id: "PF-GLB-EA-EDSM-0001",
    title: "Enterprise Data Schema Manual",
    group: "Enterprise architecture",
    issue: "Rev 0",
    purpose: "Canonical structures for controlled programme data.",
    file: "PF-GLB-EA-EDSM-0001_Enterprise_Data_Schema_Manual_Rev0_Corrected.pdf",
  },
  {
    id: "PF-GLB-EA-DAT-0001",
    title: "Metadata Implementation Pack",
    group: "Mobilisation & data",
    issue: "Issue 0.1",
    purpose: "Practical metadata, sidecar and validation controls.",
    file: "PF-GLB-EA-DAT-0001_Project_Falcon_Metadata_Implementation_Pack_Issue_0.1.pdf",
  },
  {
    id: "PF-GLB-PLN-MOB-0001",
    title: "Phase 1 Mobilisation & Intelligence Register Package",
    group: "Mobilisation & data",
    issue: "Issue 0.1",
    purpose: "Mobilises country evidence, ownership and review cadence.",
    file: "PF-GLB-PLN-MOB-0001_Phase_1_Mobilisation_and_Intelligence_Register_Package_Issue_0.1.pdf",
  },
  {
    id: "PF-UAE-MKT-OVR-0001",
    title: "UAE Country & Market Overview",
    group: "UAE intelligence",
    issue: "Issue 0.1",
    purpose: "Country baseline and initial market positioning.",
    file: "PF-UAE-MKT-OVR-0001_UAE_Country_and_Market_Overview_Issue_0.1.pdf",
  },
  {
    id: "PF-UAE-MKT-ECO-0001",
    title: "UAE Economy & Investment Outlook",
    group: "UAE intelligence",
    issue: "Issue 0.1",
    purpose: "Macroeconomic, investment and demand context.",
    file: "PF-UAE-MKT-ECO-0001_UAE_Economy_and_Investment_Outlook_Issue_0.1.pdf",
  },
  {
    id: "PF-UAE-MKT-CON-0001",
    title: "UAE Construction Market",
    group: "UAE intelligence",
    issue: "Issue 0.1",
    purpose: "Construction demand, sector signals and entry implications.",
    file: "PF-UAE-MKT-CON-0001_UAE_Construction_Market_Issue_0.1.pdf",
  },
  {
    id: "PF-UAE-MKT-DEM-0001",
    title: "UAE Demographics & Workforce Context",
    group: "UAE intelligence",
    issue: "Issue 0.1",
    purpose: "Population, labour market and workforce evidence.",
    file: "PF-UAE-MKT-DEM-0001_UAE_Demographics_and_Workforce_Context_Issue_0.1.pdf",
  },
  {
    id: "PF-UAE-MKT-GOV-0001",
    title: "UAE Government & Institutional Structure",
    group: "UAE intelligence",
    issue: "Issue 0.1",
    purpose: "Institutional, regulatory and procurement context.",
    file: "PF-UAE-MKT-GOV-0001_UAE_Government_and_Institutional_Structure_Issue_0.1.pdf",
  },
  {
    id: "PF-UAE-MKT-INV-0001",
    title: "UAE Infrastructure Investment Pipeline",
    group: "UAE intelligence",
    issue: "Issue 0.1",
    purpose: "A governed research baseline for pipeline screening and prioritisation.",
    file: "PF-UAE-MKT-INV-0001_UAE_Infrastructure_Investment_Pipeline_Issue_0.1.pdf",
  },
  {
    id: "PF-UAE-MKT-ENT-0001",
    title: "UAE Market Entry & Establishment Environment",
    group: "UAE intelligence",
    issue: "Issue 0.1",
    status: "For Stakeholder Review",
    purpose: "Market-entry, establishment and operating-environment evidence for the UAE decision pathway.",
    file: "PF-UAE-MKT-ENT-0001_UAE_Market_Entry_and_Establishment_Environment_Issue_0.1.pdf",
    latest: true,
  },
];

const phases = [
  {
    phase: "P0",
    gate: "F0",
    title: "Foundation",
    state: "Closed",
    period: "Complete",
    purpose: "Create the controlled programme foundation required for consistent evidence, decisions and delivery.",
    activities: ["Establish governance and decision rights", "Define ontology, metadata and repository controls", "Set the programme structure, registers and assurance rules"],
    outputs: ["Foundation manuals", "Programme work breakdown structure", "Gate F0 closure package"],
    decision: "Gate F0 — Foundation Ready",
    contribution: "Provides the common rules, language and information architecture used by every later workstream and country pathway.",
  },
  {
    phase: "P1",
    gate: "M1",
    title: "Country & sector evidence",
    state: "Active",
    period: "Current",
    purpose: "Build decision-grade country, sector, client and opportunity evidence using the UAE as the first controlled implementation pattern.",
    activities: ["Develop country and sector intelligence", "Screen market-entry conditions, clients and opportunities", "Validate evidence quality, sources and analytical coverage"],
    outputs: ["UAE intelligence series", "Market and opportunity registers", "Country evidence synthesis"],
    decision: "Gate M1 — Market Evidence Ready",
    contribution: "Converts broad market ambition into a traceable view of where demand exists, how entry could work and which evidence gaps remain.",
  },
  {
    phase: "P2",
    gate: "B1",
    title: "Business model & finance",
    state: "Planned",
    period: "Next horizon",
    purpose: "Translate validated market evidence into a viable service, operating and financial model.",
    activities: ["Define priority services and customer propositions", "Design the organisation and operating model", "Model revenue, cost, funding, risk and performance scenarios"],
    outputs: ["Business model", "Operating-model design", "Financial model and risk case"],
    decision: "Gate B1 — Business Model Ready",
    contribution: "Tests whether the proposed enterprise can create value, operate sustainably and scale under realistic market conditions.",
  },
  {
    phase: "P3",
    gate: "F1",
    title: "Comparative decision",
    state: "Planned",
    period: "Decision horizon",
    purpose: "Compare country, establishment and investment options on a consistent evidence base.",
    activities: ["Evaluate strategic options and trade-offs", "Test sensitivity to risk and uncertainty", "Prepare the integrated recommendation and decision record"],
    outputs: ["Comparative decision matrix", "Strategic recommendation", "Approved decision record"],
    decision: "Gate F1 — Strategic Establishment Decision",
    contribution: "Creates the formal point at which evidence is converted into an approved direction, scope and investment mandate.",
  },
  {
    phase: "P4",
    gate: "R1",
    title: "Establishment readiness",
    state: "Planned",
    period: "Mobilisation horizon",
    purpose: "Convert the approved strategy into a launchable enterprise with controlled people, process and system readiness.",
    activities: ["Complete legal, regulatory and organisational mobilisation", "Deploy technical, commercial and delivery controls", "Verify systems, resources, competencies and launch dependencies"],
    outputs: ["Establishment plan", "Operational readiness pack", "Launch controls and acceptance evidence"],
    decision: "Gate R1 — Enterprise Ready",
    contribution: "Turns the selected business model into an executable organisation that can win and deliver work with defined accountability.",
  },
  {
    phase: "P5",
    gate: "L1",
    title: "Launch & improvement",
    state: "Planned",
    period: "Operating horizon",
    purpose: "Launch the enterprise, measure performance and improve the operating system through controlled learning.",
    activities: ["Commence controlled operations", "Monitor commercial, technical and delivery performance", "Capture lessons, improve standards and scale proven practices"],
    outputs: ["Launch review", "Performance and assurance reports", "Improvement backlog and controlled updates"],
    decision: "Gate L1 — Learning & Scale Review",
    contribution: "Establishes a repeatable improvement cycle so the enterprise can adapt, retain knowledge and scale without losing control.",
  },
];

const workstreams = [
  ["WS-01", "Governance", "Defines who may decide, approve and release. Maintains assurance, accountability and the controlled records behind material programme choices."],
  ["WS-02", "Enterprise knowledge", "Organises the common language, data structures and institutional memory so knowledge remains searchable, reusable and consistent across teams."],
  ["WS-03", "Market intelligence", "Builds traceable country, sector, client, competitor and opportunity evidence to support entry, positioning and prioritisation decisions."],
  ["WS-04", "Business establishment", "Converts the chosen strategy into a legal entity, operating model, organisation structure, mobilisation plan and practical establishment pathway."],
  ["WS-05", "Technical excellence", "Defines the engineering disciplines, standards, design assurance and capability needed to deliver credible, repeatable technical outcomes."],
  ["WS-06", "Commercial & financial", "Designs services, pricing, financial models, risk controls and performance measures that keep the enterprise commercially sustainable."],
  ["WS-07", "Operations & delivery", "Creates the project lifecycle, procedures, delivery systems and assurance controls required to execute work consistently from pursuit to close-out."],
  ["WS-08", "AI & automation", "Introduces governed automation where it improves speed and consistency, while retaining human approval for legal, commercial and strategic decisions."],
  ["WS-09", "Reusable assets", "Turns approved templates, tools, guidance and lessons into controlled assets that reduce rework and improve every subsequent project."],
];

const architectureConcepts = [
  {
    code: "01",
    title: "Ontology — a controlled common language",
    copy: "Defines what people, organisations, markets, projects, systems and documents mean, and how they relate. The same concept is interpreted consistently by stakeholders, software and future agents.",
  },
  {
    code: "02",
    title: "Metadata — structured labels",
    copy: "Adds reliable fields such as document ID, owner, country, sector, status, source and review date. Records can then be identified, searched, filtered, validated and related without relying on a filename.",
  },
  {
    code: "03",
    title: "Machine-readable records",
    copy: "Stores key information in predictable fields and controlled registers. Software can interpret the record directly instead of guessing meaning from prose, folders or inconsistent naming.",
  },
  {
    code: "04",
    title: "Provenance & lineage",
    copy: "Connects a statement, figure or recommendation back through its evidence record to the original source. Conclusions remain reviewable and accountable as information is reused or updated.",
  },
  {
    code: "05",
    title: "Controlled file architecture",
    copy: "Separates evidence, data, working records and approved publications within an agreed hierarchy. The location and status of an asset remain clear to people and machines throughout its lifecycle.",
  },
  {
    code: "06",
    title: "Agent-ready workflows",
    copy: "Enables future agents to retrieve, compare, monitor and draft with the correct context. Human owners still hold release, interpretation and investment decisions, preserving control and accountability.",
  },
];

const agentZones = [
  {
    key: "research",
    number: "01",
    title: "Research & source monitoring",
    copy: "Agents can scan authorised sources, detect changes, classify evidence and prepare traceable updates for review.",
    control: "Source authority, access date and evidence lineage remain mandatory.",
  },
  {
    key: "reports",
    number: "02",
    title: "Controlled report production",
    copy: "Agents can assemble evidence packs, refresh figures and draft controlled deliverables from canonical data.",
    control: "Human review and release approval remain compulsory.",
  },
  {
    key: "pipeline",
    number: "03",
    title: "Opportunity intelligence",
    copy: "Agents can monitor project signals, apply screening rules and surface records needing expert attention.",
    control: "Bid/no-bid and investment decisions remain human-held gates.",
  },
  {
    key: "assurance",
    number: "04",
    title: "Metadata & assurance",
    copy: "Agents can validate naming, completeness, sidecars, registers and cross-document consistency.",
    control: "Exceptions are escalated; controls are never silently bypassed.",
  },
];

const slides = [
  {
    kicker: "Programme identity",
    title: "CODE NAME: PROJECT FALCON",
    body: "A controlled enterprise-establishment programme. The approved establishment name will replace the code name after the strategic decision.",
  },
  {
    kicker: "The ambition",
    title: "Build the enterprise before launching the enterprise.",
    body: "Project Falcon converts ambition into evidence, governed choices and an implementable engineering operating system—reducing avoidable establishment risk.",
  },
  {
    kicker: "The method",
    title: "Six phases. Six gates. One evidence chain.",
    body: "Each phase produces controlled evidence for a defined decision gate, from foundation readiness through market evidence, business model, establishment and launch.",
  },
  {
    kicker: "The system",
    title: "Nine workstreams operate as one enterprise architecture.",
    body: "Governance, knowledge, intelligence, establishment, technical excellence, commercial controls, operations, AI and reusable assets are designed together.",
  },
  {
    kicker: "AI-ready by design",
    title: "Agents work inside governed operating zones.",
    body: "Canonical data, traceable evidence and release gates allow agents to accelerate repeatable work while human owners retain approvals and material decisions.",
  },
  {
    kicker: "Current command position",
    title: "F0 is closed. Phase 1 is active. UAE is the first implementation pattern.",
    body: "The latest controlled asset is the UAE Market Entry and Establishment Environment, issued for stakeholder review as part of the Gate M1 evidence pathway.",
  },
];

const filters = [
  "All",
  "Foundation & governance",
  "Enterprise architecture",
  "Mobilisation & data",
  "UAE intelligence",
];

function Counter({ value }: { value: number }) {
  const [shown, setShown] = useState(0);

  useEffect(() => {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) {
      const reducedFrame = requestAnimationFrame(() => setShown(value));
      return () => cancelAnimationFrame(reducedFrame);
    }
    const start = performance.now();
    let frame = 0;
    const tick = (now: number) => {
      const progress = Math.min((now - start) / 1100, 1);
      setShown(Math.round(value * (1 - Math.pow(1 - progress, 3))));
      if (progress < 1) frame = requestAnimationFrame(tick);
    };
    frame = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(frame);
  }, [value]);

  return <>{shown}</>;
}

function Arrow() {
  return <span aria-hidden="true">↗</span>;
}

function BackboneBranch({
  node,
  depth,
  selectedId,
  expandedIds,
  onSelect,
  onToggle,
}: {
  node: BackboneNode;
  depth: number;
  selectedId: string;
  expandedIds: string[];
  onSelect: (id: string) => void;
  onToggle: (id: string) => void;
}) {
  const hasChildren = Boolean(node.children?.length);
  const expanded = expandedIds.includes(node.id);
  const statusClass = node.status.toLowerCase().replace(" ", "-");

  return (
    <div className="backbone-branch">
      <div className={`backbone-row ${selectedId === node.id ? "selected" : ""}`} style={{ paddingLeft: `${14 + depth * 23}px` }}>
        <button
          className={`tree-toggle ${hasChildren ? "has-children" : ""}`}
          onClick={() => hasChildren && onToggle(node.id)}
          aria-label={hasChildren ? `${expanded ? "Collapse" : "Expand"} ${node.label}` : `${node.label} has no subfolders shown`}
          disabled={!hasChildren}
        >
          {hasChildren ? (expanded ? "−" : "+") : "·"}
        </button>
        <button className="tree-select" onClick={() => onSelect(node.id)} aria-pressed={selectedId === node.id}>
          <span className="folder-symbol" aria-hidden="true" />
          <strong>{node.label}</strong>
          <small className={`tree-status ${statusClass}`}>{node.status}</small>
        </button>
      </div>
      {hasChildren && expanded && (
        <div className="backbone-children">
          {node.children?.map((child) => (
            <BackboneBranch
              key={child.id}
              node={child}
              depth={depth + 1}
              selectedId={selectedId}
              expandedIds={expandedIds}
              onSelect={onSelect}
              onToggle={onToggle}
            />
          ))}
        </div>
      )}
    </div>
  );
}

export default function Home() {
  const [filter, setFilter] = useState("All");
  const [query, setQuery] = useState("");
  const [selectedPhase, setSelectedPhase] = useState(1);
  const [selectedAgent, setSelectedAgent] = useState(0);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [presentationOpen, setPresentationOpen] = useState(false);
  const [slide, setSlide] = useState(0);
  const [selectedBackboneId, setSelectedBackboneId] = useState("03");
  const [expandedBackboneIds, setExpandedBackboneIds] = useState(["00", "01", "03", "03-sectors", "04"]);
  const [viewerIndex, setViewerIndex] = useState<number | null>(null);
  const viewerRef = useRef<HTMLDivElement>(null);
  const lastFocusedRef = useRef<HTMLElement | null>(null);
  const viewerOpen = viewerIndex !== null;

  const filteredDocuments = useMemo(() => {
    const term = query.trim().toLowerCase();
    return documents.filter((document) => {
      const groupMatch = filter === "All" || document.group === filter;
      const searchMatch =
        !term ||
        `${document.id} ${document.title} ${document.purpose}`
          .toLowerCase()
          .includes(term);
      return groupMatch && searchMatch;
    });
  }, [filter, query]);

  useEffect(() => {
    const elements = document.querySelectorAll<HTMLElement>("[data-reveal]");
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 },
    );
    elements.forEach((element) => observer.observe(element));
    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        setPresentationOpen(false);
        setMobileOpen(false);
        setViewerIndex(null);
      }
      if (!presentationOpen) return;
      if (event.key === "ArrowRight" || event.key === " ") {
        event.preventDefault();
        setSlide((current) => Math.min(current + 1, slides.length - 1));
      }
      if (event.key === "ArrowLeft") {
        setSlide((current) => Math.max(current - 1, 0));
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [presentationOpen]);

  useEffect(() => {
    if (!viewerOpen) return;
    lastFocusedRef.current = document.activeElement as HTMLElement | null;
    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      document.body.style.overflow = previousOverflow;
      lastFocusedRef.current?.focus();
    };
  }, [viewerOpen]);

  const activePhase = phases[selectedPhase];
  const activeAgent = agentZones[selectedAgent];
  const viewerDocument = viewerIndex === null ? null : documents[viewerIndex];
  const latestDocumentIndex = documents.findIndex((document) => document.latest);
  const selectedBackbone = allBackboneNodes.find((node) => node.id === selectedBackboneId) ?? backbone.nodes[0];
  const selectedBackboneStatusClass = selectedBackbone.status.toLowerCase().replace(" ", "-");
  const toggleBackbone = (id: string) => {
    setExpandedBackboneIds((current) =>
      current.includes(id) ? current.filter((item) => item !== id) : [...current, id],
    );
  };
  const showPreviousDocument = () => {
    setViewerIndex((current) => current === null ? 0 : (current - 1 + documents.length) % documents.length);
  };
  const showNextDocument = () => {
    setViewerIndex((current) => current === null ? 0 : (current + 1) % documents.length);
  };
  const toggleViewerFullscreen = async () => {
    if (!viewerRef.current) return;
    try {
      if (document.fullscreenElement) {
        await document.exitFullscreen();
      } else {
        await viewerRef.current.requestFullscreen();
      }
    } catch {
      // The viewer remains usable when a browser blocks the Fullscreen API.
    }
  };

  return (
    <main>
      <header className="site-header">
        <a className="brand" href="#top" aria-label="Project Falcon command centre">
          <span className="brand-mark">PF</span>
          <span>
            Project Falcon
            <small>Programme command centre</small>
          </span>
        </a>
        <nav className={mobileOpen ? "nav-open" : ""} aria-label="Primary navigation">
          <a href="#overview" onClick={() => setMobileOpen(false)}>Overview</a>
          <a href="#roadmap" onClick={() => setMobileOpen(false)}>Roadmap</a>
          <a href="#backbone" onClick={() => setMobileOpen(false)}>Backbone</a>
          <a href="#system" onClick={() => setMobileOpen(false)}>Operating system</a>
          <a href="#ai-ready" onClick={() => setMobileOpen(false)}>AI-ready</a>
          <a href="#documents" onClick={() => setMobileOpen(false)}>Documents</a>
        </nav>
        <div className="header-actions">
          <button className="briefing-button" onClick={() => { setSlide(0); setPresentationOpen(true); }}>
            Launch briefing <span aria-hidden="true">▸</span>
          </button>
          <button
            className="menu-button"
            aria-label="Toggle navigation"
            aria-expanded={mobileOpen}
            onClick={() => setMobileOpen((open) => !open)}
          >
            <span />
            <span />
          </button>
        </div>
      </header>

      <section className="hero shell" id="top">
        <div className="hero-copy" data-reveal>
          <p className="signal-label"><span /> Controlled enterprise-establishment programme</p>
          <h1><span>CODE NAME:</span> PROJECT FALCON</h1>
          <p className="hero-lead">
            Designing the evidence, governance and operating system required to establish a scalable,
            technology-enabled engineering enterprise.
          </p>
          <p className="hero-note">
            Project Falcon is a temporary programme identity. The approved establishment name will be
            incorporated after the strategic establishment decision.
          </p>
          <div className="status-row">
            <span className="status-pill"><i /> Gate F0 closed</span>
            <span className="status-pill active"><i /> Phase 1 UAE active</span>
            <span className="status-pill ai"><i /> AI-ready architecture</span>
          </div>
          <div className="hero-actions">
            <a className="primary-action" href="#overview">Enter command centre <span aria-hidden="true">↓</span></a>
            <a className="quiet-action" href="#latest">View latest deliverable <Arrow /></a>
          </div>
        </div>

        <div className="programme-status-visual" data-reveal aria-label="Programme status: Foundation closed, Phase 1 active, UAE active and KSA deferred">
          <div className="status-visual-grid" />
          <div className="status-visual-header">
            <div>
              <span className="status-eyebrow">Programme position / 22.07.2026</span>
              <strong>Evidence to enterprise</strong>
            </div>
            <span className="status-sequence">P1 / 06</span>
          </div>

          <div className="current-position">
            <div className="position-code"><span>ACTIVE PHASE</span><strong>P1</strong></div>
            <div>
              <small>Country & sector evidence</small>
              <h2>UAE intelligence pathway in production</h2>
              <p>Controlled market, establishment and opportunity evidence is being assembled for Gate M1.</p>
            </div>
          </div>

          <div className="programme-phase-track" aria-label="Progress through the six-phase programme">
            {phases.map((phase, index) => (
              <div key={phase.phase} className={index === 0 ? "complete" : index === 1 ? "active" : "queued"}>
                <i />
                <span>{phase.phase}</span>
                <small>{index === 0 ? "Closed" : index === 1 ? "Active" : "Planned"}</small>
              </div>
            ))}
          </div>

          <div className="country-pathways">
            <article className="pathway-card active">
              <div><span>UAE</span><b>ACTIVE</b></div>
              <p>First controlled country pattern</p>
              <i aria-hidden="true" />
            </article>
            <article className="pathway-card deferred">
              <div><span>KSA</span><b>DEFERRED</b></div>
              <p>Activates after UAE pattern validation</p>
              <i aria-hidden="true" />
            </article>
          </div>

          <div className="foundation-status">
            <span><i /> F0 FOUNDATION</span>
            <strong>CLOSED · CONTROLS OPERATIONAL</strong>
          </div>
        </div>
      </section>

      <section className="metric-strip shell" aria-label="Programme evidence metrics">
        {[
          [15, "Controlled assets", "Governed programme and intelligence deliverables"],
          [104, "Controlled sources", "Registered references in the evidence system"],
          [127, "Evidence links", "Traceable uses connecting claims to sources"],
          [42, "Derived figures", "Reusable, controlled analytical outputs"],
        ].map(([value, label, note]) => (
          <article key={String(label)}>
            <strong><Counter value={Number(value)} /></strong>
            <div><span>{label}</span><small>{note}</small></div>
          </article>
        ))}
      </section>

      <section className="content-section shell" id="overview">
        <div className="section-intro" data-reveal>
          <p className="signal-label"><span /> Mission overview</p>
          <h2>A controlled pathway from market evidence to an operating engineering enterprise.</h2>
          <p>
            Project Falcon establishes the decision evidence and enterprise operating architecture required
            for a scalable engineering organisation. Country and sector intelligence is developed alongside
            governance, knowledge, technical, commercial and delivery systems so the eventual enterprise can
            be evaluated, established and operated as one controlled system.
          </p>
        </div>

        <div className="mission-grid">
          <article className="mission-card featured" data-reveal>
            <span className="card-index">01 / WHY</span>
            <h3>Reduce avoidable establishment risk.</h3>
            <p>
              Replace fragmented assumptions with an auditable evidence chain. Major choices are made at
              explicit gates, with the right information, ownership and assurance.
            </p>
            <div className="mission-line"><span>Ambition</span><i>→</i><span>Evidence</span><i>→</i><span>Decision</span></div>
          </article>
          <article className="mission-card" data-reveal>
            <span className="card-index">02 / WHAT</span>
            <h3>Build an Enterprise Engineering Operating System.</h3>
            <p>
              Create the connected governance, knowledge, market intelligence, technical standards,
              commercial controls and delivery methods that allow the future enterprise to scale.
            </p>
          </article>
          <article className="mission-card" data-reveal>
            <span className="card-index">03 / HOW</span>
            <h3>Progress through controlled phases and gates.</h3>
            <p>
              Six phases convert research into decisions and decisions into implementation. Every phase has
              defined outputs, acceptance evidence and a named decision gate.
            </p>
          </article>
          <article className="mission-card accent" data-reveal>
            <span className="card-index">04 / OUTCOME</span>
            <h3>A scalable enterprise, ready to operate and improve.</h3>
            <p>
              The result is not a folder of reports. It is a reusable institutional capability: evidence,
              processes, controls and digital assets that can support countries, sectors and delivery teams.
            </p>
          </article>
        </div>

        <div className="global-pattern" data-reveal>
          <div>
            <span className="card-index">GLOBAL PROGRAMME / CONTROLLED IMPLEMENTATION</span>
            <h3>Global by design. UAE first by sequence.</h3>
          </div>
          <p>
            The programme is not UAE-only. The UAE is the first controlled implementation pattern for Phase 1
            market intelligence. Once the method and Gate M1 evidence are validated, the pattern can be applied
            to KSA and future markets without rebuilding the programme architecture from zero.
          </p>
          <div className="market-sequence" aria-label="Country implementation sequence">
            <span className="complete">Global foundation <b>closed</b></span>
            <i>→</i>
            <span className="current">UAE pattern <b>active</b></span>
            <i>→</i>
            <span>KSA pattern <b>after validation</b></span>
            <i>→</i>
            <span>Future markets <b>scalable</b></span>
          </div>
        </div>
      </section>

      <section className="roadmap-section" id="roadmap">
        <div className="shell">
          <div className="section-intro split" data-reveal>
            <div>
              <p className="signal-label"><span /> Programme trajectory</p>
              <h2>Six phases. Six decision gates.</h2>
            </div>
            <p>
              Select any phase to inspect its purpose, principal activities, controlled outputs, exit gate and
              contribution to the eventual operating enterprise. Phase logic ensures that each decision is supported
              by an auditable evidence package and an explicit acceptance point.
            </p>
          </div>

          <div className="roadmap-console" data-reveal>
            <div className="phase-rail" role="tablist" aria-label="Programme phases">
              {phases.map((phase, index) => (
                <button
                  key={phase.phase}
                  role="tab"
                  aria-selected={selectedPhase === index}
                  className={`${phase.state.toLowerCase()} ${selectedPhase === index ? "selected" : ""}`}
                  onClick={() => setSelectedPhase(index)}
                  style={{ animationDelay: `${index * 90}ms` }}
                >
                  <span>{phase.phase}</span>
                  <i />
                  <small>{phase.title}</small>
                </button>
              ))}
            </div>
            <div className="phase-detail" role="tabpanel" key={activePhase.phase}>
              <div className="phase-detail-heading">
                <div className="phase-code">
                  <span>{activePhase.phase}</span>
                  <b>{activePhase.gate}</b>
                </div>
                <div>
                  <p className="card-index">{activePhase.period} / {activePhase.state}</p>
                  <h3>{activePhase.title}</h3>
                  <p>{activePhase.purpose}</p>
                </div>
              </div>
              <div className="phase-information-grid">
                <article>
                  <small>Principal activities</small>
                  <ul>{activePhase.activities.map((activity) => <li key={activity}>{activity}</li>)}</ul>
                </article>
                <article>
                  <small>Controlled outputs</small>
                  <ul>{activePhase.outputs.map((output) => <li key={output}>{output}</li>)}</ul>
                </article>
                <article className="decision-output">
                  <small>Decision / exit gate</small>
                  <strong>{activePhase.decision}</strong>
                </article>
                <article className="enterprise-contribution">
                  <small>Contribution to the operating enterprise</small>
                  <p>{activePhase.contribution}</p>
                </article>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="backbone-section" id="backbone">
        <div className="shell">
          <div className="section-intro split" data-reveal>
            <div>
              <p className="signal-label"><span /> Enterprise backbone</p>
              <h2>The digital structure of the future enterprise.</h2>
            </div>
            <p>
              This controlled hierarchy shows where programme evidence, country intelligence, operating
              systems and reusable enterprise assets will live. Expand a branch to inspect the approved
              structure; select a folder to see its purpose, delivery horizon and responsible workstream.
            </p>
          </div>

          <div className="backbone-metrics" data-reveal>
            <div><strong>16</strong><span>Top-level enterprise domains</span></div>
            <div><strong>02</strong><span>Country implementation workspaces</span></div>
            <div><strong>12</strong><span>Priority-sector workspaces</span></div>
            <div><strong>01</strong><span>Controlled evidence chain</span></div>
          </div>

          <div className="backbone-console" data-reveal>
            <div className="tree-panel">
              <div className="tree-toolbar">
                <div>
                  <span className="live-indicator"><i /> Repository structure baseline</span>
                  <small>{backbone.snapshot.date}</small>
                </div>
                <div>
                  <button onClick={() => setExpandedBackboneIds(expandableBackboneIds)}>Expand all</button>
                  <button onClick={() => setExpandedBackboneIds([])}>Collapse all</button>
                </div>
              </div>
              <div className="tree-root">
                <span className="root-mark">PF</span>
                <div><strong>CODE NAME: PROJECT FALCON</strong><small>Enterprise repository root</small></div>
              </div>
              <div className="tree-branches">
                {backbone.nodes.map((node) => (
                  <BackboneBranch
                    key={node.id}
                    node={node}
                    depth={0}
                    selectedId={selectedBackboneId}
                    expandedIds={expandedBackboneIds}
                    onSelect={setSelectedBackboneId}
                    onToggle={toggleBackbone}
                  />
                ))}
              </div>
            </div>

            <aside className="backbone-detail" aria-live="polite">
              <div className="detail-topline">
                <span>Selected enterprise domain</span>
                <small className={`tree-status ${selectedBackboneStatusClass}`}>{selectedBackbone.status}</small>
              </div>
              <span className="detail-folder" aria-hidden="true" />
              <p className="detail-path">/{selectedBackbone.path}</p>
              <h3>{selectedBackbone.label}</h3>
              <p className="detail-copy">{selectedBackbone.description}</p>
              <dl>
                <div><dt>Delivery horizon</dt><dd>{selectedBackbone.phase}</dd></div>
                <div><dt>Primary ownership</dt><dd>{selectedBackbone.workstream}</dd></div>
                <div><dt>Visible child branches</dt><dd>{selectedBackbone.children?.length ?? 0}</dd></div>
              </dl>
              <a
                className="backbone-link"
                href={`https://github.com/APPS-MISC/Project-Falcon/tree/main/${selectedBackbone.path}`}
                target="_blank"
                rel="noreferrer"
              >
                Open authorised GitHub path <Arrow />
              </a>
              <div className="public-boundary">
                <span>PUBLIC-VIEW CONTROL</span>
                <p>This graphic exposes the approved programme hierarchy only. Working filenames and source-level inventory are maintained in the GitHub repository.</p>
              </div>
            </aside>
          </div>

          <div className="backbone-legend" data-reveal>
            <div><i className="populated" /> Populated</div>
            <div><i className="active-build" /> Active build</div>
            <div><i className="planned" /> Planned capacity</div>
            <div><i className="internal" /> Protected working area</div>
            <a href={backbone.snapshot.sourceUrl} target="_blank" rel="noreferrer">
              View structure-baseline commit <Arrow />
            </a>
          </div>
        </div>
      </section>

      <section className="content-section shell" id="system">
        <div className="section-intro split" data-reveal>
          <div>
            <p className="signal-label"><span /> Enterprise operating system</p>
            <h2>Nine workstreams. One connected system.</h2>
          </div>
          <p>
            Establishing the enterprise means designing more than its market strategy. Project Falcon develops
            the institutional capabilities needed to govern, sell, engineer, deliver, learn and scale.
          </p>
        </div>
        <div className="workstream-grid">
          {workstreams.map(([code, title, copy], index) => (
            <article key={code} data-reveal className={index === 7 ? "ai-stream" : ""}>
              <span>{code}</span>
              <h3>{title}</h3>
              <p>{copy}</p>
              <i aria-hidden="true">{String(index + 1).padStart(2, "0")}</i>
            </article>
          ))}
        </div>
      </section>

      <section className="ai-section" id="ai-ready">
        <div className="shell">
          <div className="ai-heading" data-reveal>
            <div>
              <p className="signal-label light"><span /> AI-ready enterprise architecture</p>
              <h2>Agents can accelerate the work—without bypassing control.</h2>
            </div>
            <p>
              AI readiness begins with information discipline, not with an AI tool. Project Falcon is creating
              a controlled language, structured labels, machine-readable records and a traceable evidence chain
              so future software and agents can interpret context reliably. Accountable people retain approvals,
              expert interpretation and material decisions.
            </p>
          </div>

          <div className="architecture-explainer" data-reveal>
            {architectureConcepts.map((concept) => (
              <article key={concept.code}>
                <span>{concept.code}</span>
                <h3>{concept.title}</h3>
                <p>{concept.copy}</p>
              </article>
            ))}
          </div>

          <div className="platform-analogy" data-reveal>
            <div>
              <span className="card-index">STAKEHOLDER ANALOGY / STRUCTURED ENTERPRISE DATA</span>
              <h3>Designed around the same information principle used by modern enterprise data environments.</h3>
            </div>
            <p>
              Platforms such as Microsoft Fabric and Palantir organise information through defined data models,
              relationships, catalogues and lineage. Project Falcon applies a conceptually similar discipline to
              its repository and records so information can be connected and machine-readable. The architecture
              does not depend on either platform; it preserves the option to integrate with suitable enterprise
              technology later.
            </p>
          </div>

          <div className="agent-flow" data-reveal aria-label="Agent-ready operating flow">
            {[
              ["01", "Authoritative sources"],
              ["02", "Evidence & lineage"],
              ["03", "Canonical data"],
              ["04", "Agent workflows"],
              ["05", "Human gates"],
              ["06", "Enterprise decisions"],
            ].map(([number, label], index) => (
              <div key={number}>
                <span>{number}</span><strong>{label}</strong>{index < 5 && <i>→</i>}
              </div>
            ))}
          </div>

          <div className="agent-console" data-reveal>
            <div className="agent-tabs" role="tablist" aria-label="Agent operating zones">
              {agentZones.map((zone, index) => (
                <button
                  key={zone.key}
                  role="tab"
                  aria-selected={selectedAgent === index}
                  className={selectedAgent === index ? "selected" : ""}
                  onClick={() => setSelectedAgent(index)}
                >
                  <span>{zone.number}</span>{zone.title}
                </button>
              ))}
            </div>
            <div className="agent-detail" role="tabpanel">
              <span className="agent-orbit" aria-hidden="true"><i /><i /><i /></span>
              <p className="card-index">AGENT-RUN OPERATING ZONE / {activeAgent.number}</p>
              <h3>{activeAgent.title}</h3>
              <p>{activeAgent.copy}</p>
              <div><small>Control boundary</small><strong>{activeAgent.control}</strong></div>
            </div>
          </div>

          <div className="human-gates" data-reveal>
            <span>Human-held gates</span>
            <strong>Release approval</strong>
            <strong>Legal & commercial interpretation</strong>
            <strong>Market-entry decision</strong>
            <strong>Bid / no-bid decision</strong>
          </div>
        </div>
      </section>

      <section className="content-section shell" id="latest">
        <div className="section-intro split" data-reveal>
          <div>
            <p className="signal-label"><span /> Latest controlled release</p>
            <h2>Market entry and establishment environment.</h2>
          </div>
          <p>
            The latest UAE intelligence deliverable examines the practical environment for market entry and
            establishment. It supports stakeholder review of how an engineering enterprise could be formed,
            positioned and operated within the UAE pathway.
          </p>
        </div>

        <article className="latest-card" data-reveal>
          <div className="latest-main">
            <div className="release-line">
              <span>NEW RELEASE</span>
              <i />
              <small>Issue 0.1 · For Stakeholder Review</small>
            </div>
            <p className="document-id">PF-UAE-MKT-ENT-0001</p>
            <h3>UAE Market Entry<br />& Establishment Environment</h3>
            <p>
              A controlled assessment of entry pathways, establishment conditions and the operating context
              that will shape the Phase 1 UAE decision package.
            </p>
            <div className="latest-actions">
              <button className="primary-action" onClick={() => setViewerIndex(latestDocumentIndex)}>
                Open in document viewer <Arrow />
              </button>
              <a className="quiet-action light-link" href="#documents">Browse controlled library <span aria-hidden="true">↓</span></a>
            </div>
          </div>
          <div className="latest-intelligence">
            <p className="card-index">DECISION COVERAGE</p>
            <div><strong>ENTRY</strong><span>Market-entry pathways and conditions</span></div>
            <div><strong>FORM</strong><span>Establishment environment and constraints</span></div>
            <div><strong>OPERATE</strong><span>Practical operating implications</span></div>
            <div className="next-delivery">
              <small>Controlled status</small>
              <strong>FOR STAKEHOLDER REVIEW</strong>
              <span>Issue 0.1 · Phase 1 / Gate M1 evidence</span>
            </div>
          </div>
        </article>
      </section>

      <section className="documents-section" id="documents">
        <div className="shell">
          <div className="section-intro split" data-reveal>
            <div>
              <p className="signal-label"><span /> Controlled document library</p>
              <h2>Open the evidence behind the programme.</h2>
            </div>
            <p>
              Select a document title to review the controlled PDF without leaving the command centre. Files
              remain governed in the GitHub repository. Published copies are served directly from this website.
            </p>
          </div>

          <div className="library-controls" data-reveal>
            <div className="filter-row" role="group" aria-label="Filter documents">
              {filters.map((item) => (
                <button key={item} className={filter === item ? "active" : ""} onClick={() => setFilter(item)}>{item}</button>
              ))}
            </div>
            <label className="search-box">
              <span aria-hidden="true">⌕</span>
              <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search by title or document ID" />
            </label>
          </div>

          <div className="document-count">Showing {filteredDocuments.length} of {documents.length} controlled assets</div>
          <div className="document-list">
            {filteredDocuments.map((document, index) => {
              const documentIndex = documents.findIndex((item) => item.id === document.id);
              return (
                <article key={document.id} className="document-row" data-reveal>
                  <span className="doc-number">{String(index + 1).padStart(2, "0")}</span>
                  <div className="doc-name">
                    <small>
                      {document.id}
                      {document.latest && <b>LATEST</b>}
                      {document.status && <em>{document.status}</em>}
                    </small>
                    <button onClick={() => setViewerIndex(documentIndex)}>{document.title}</button>
                  </div>
                  <span className="doc-group">{document.group}</span>
                  <span className="doc-issue">{document.issue}</span>
                  <button className="doc-open" onClick={() => setViewerIndex(documentIndex)}>View <Arrow /></button>
                </article>
              );
            })}
          </div>
          {filteredDocuments.length === 0 && <p className="empty-state">No controlled documents match this search.</p>}
        </div>
      </section>

      <footer className="site-footer">
        <div className="shell footer-grid">
          <div>
            <span className="brand-mark">PF</span>
            <h2>CODE NAME:<br />PROJECT FALCON</h2>
          </div>
          <div>
            <p className="card-index">COMMAND POSITION</p>
            <strong>Gate F0 closed</strong>
            <strong>Phase 1 UAE active</strong>
            <strong>Latest: Market Entry & Establishment Environment</strong>
          </div>
          <div>
            <p className="card-index">CONTROL NOTICE</p>
            <p>Stakeholder command centre · Information reflects the controlled programme repository as at 22 July 2026.</p>
            <a href="https://github.com/APPS-MISC/Project-Falcon" target="_blank" rel="noreferrer">Open GitHub repository <Arrow /></a>
          </div>
        </div>
      </footer>

      {presentationOpen && (
        <div className="presentation" role="dialog" aria-modal="true" aria-label="Project Falcon stakeholder briefing">
          <div className="presentation-top">
            <span>PROJECT FALCON / STAKEHOLDER BRIEFING</span>
            <button onClick={() => setPresentationOpen(false)} aria-label="Close briefing">Close ×</button>
          </div>
          <div className="presentation-body">
            <p>{slides[slide].kicker}</p>
            <h2>{slides[slide].title}</h2>
            <div>{slides[slide].body}</div>
          </div>
          <div className="presentation-bottom">
            <span>{String(slide + 1).padStart(2, "0")} / {String(slides.length).padStart(2, "0")}</span>
            <div className="slide-progress"><i style={{ width: `${((slide + 1) / slides.length) * 100}%` }} /></div>
            <div>
              <button onClick={() => setSlide((current) => Math.max(current - 1, 0))} disabled={slide === 0}>← Previous</button>
              <button onClick={() => setSlide((current) => Math.min(current + 1, slides.length - 1))} disabled={slide === slides.length - 1}>Next →</button>
            </div>
          </div>
        </div>
      )}

      {viewerDocument && viewerIndex !== null && (
        <div
          className="document-viewer-backdrop"
          role="presentation"
          onMouseDown={(event) => event.target === event.currentTarget && setViewerIndex(null)}
        >
          <div
            className="document-viewer"
            ref={viewerRef}
            role="dialog"
            aria-modal="true"
            aria-label={`${viewerDocument.title} document viewer`}
          >
            <div className="viewer-header">
              <div>
                <span>{viewerDocument.id} · {viewerDocument.issue}</span>
                <strong>{viewerDocument.title}</strong>
              </div>
              <div className="viewer-controls">
                <button onClick={showPreviousDocument} aria-label="Open previous document">← <span>Previous</span></button>
                <button onClick={showNextDocument} aria-label="Open next document"><span>Next</span> →</button>
                <button onClick={toggleViewerFullscreen} aria-label="Toggle full-screen document viewer">⛶ <span>Full screen</span></button>
                <a href={`${pdfBase}/${viewerDocument.file}`} target="_blank" rel="noreferrer">↗ <span>New tab</span></a>
                <button autoFocus className="viewer-close" onClick={() => setViewerIndex(null)} aria-label="Close document viewer">×</button>
              </div>
            </div>
            <div className="viewer-stage">
              <iframe
                key={viewerDocument.id}
                src={`${pdfEmbedBase}/${viewerDocument.file}`}
                title={`${viewerDocument.title} PDF`}
              />
              <div className="viewer-fallback">
                <span>PDF not visible?</span>
                <a href={`${pdfBase}/${viewerDocument.file}`} target="_blank" rel="noreferrer">Open or download the controlled file <Arrow /></a>
              </div>
            </div>
            <div className="viewer-footer">
              <span>{String(viewerIndex + 1).padStart(2, "0")} / {String(documents.length).padStart(2, "0")}</span>
              <p>{viewerDocument.purpose}</p>
              <span>Escape to close</span>
            </div>
          </div>
        </div>
      )}
    </main>
  );
}
