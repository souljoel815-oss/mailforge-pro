# Architecture — MailForge Pro

```mermaid
flowchart TD
    subgraph GUI["Desktop GUI (CustomTkinter)"]
        T[Template builder\nlive preview]
        C[Contact manager\ngroups · segments]
        K[Campaign console\nsend · schedule · A/B]
        A[Domain audit\n+ spam score]
    end
    GUI --> CORE
    subgraph CORE["Application core"]
        ENG[SMTP engine\nmulti-account rotation\nnatural delays + auth headers]
        DEL[Deliverability\nMX/SPF/DMARC · content cleaning]
        REP[Reports\nPDF + Excel]
    end
    CORE --> DB[(SQLite via SQLAlchemy\ncontacts · templates\ncampaigns · engagement)]
    ENG --> SMTP[(SMTP accounts\nrotated)]
    DEL --> DNS[(DNS lookups\ndnspython)]
```

## Notes
- **Single app, whole workflow**: contacts → template → send → report, no tool-hopping.
- **Deliverability is first-class**: domain records and spam score are checked *before* sending.
- **Local-first**: all data in a local SQLite DB; nothing leaves the machine except the mail itself.
