---
title: "It Will Never Work in Theory"
template: page
---

From 2011 to 2023,
[*It Will Never Work in Theory*][nwit] tried to bridge the gulf between theory and practice in software engineering
by publishing short summaries of empirical software engineering research and hosting talks by their authors.
[This post-mortem][postmortem] describes that effort and analyzes its failure,
while the current page reprints very short summaries I've posted on Mastodon since NWIT shut down.

Wyrich et al 2022: "40 Years of Designing Code Comprehension Experiments: A Systematic Mapping Study" <https://arxiv.org/abs/2206.11102>
:   A great look back at how people have tried to measure the readability and comprehensibility of code 1979-2019. If you are building any kind of programming support tools or experimenting with LLMs for programmers, this is a great introduction to how people have tried to build goalposts in the past to evaluate success (or otherwise).

Leotta et al 2023: "An empirical study to compare three web test automation approaches: NLP-based, programmable, and capture&replay" <https://onlinelibrary.wiley.com/doi/10.1002/smr.2606>
:   The authors conclude that, "… NLP-based test automation appears to be competitive for small- to medium-sized test suites such as those considered in our empirical study. It minimizes the total cumulative cost (development and evolution) and does not require software testers with programming skills."

Suárez & Viscaíno 2023: "Stress, motivation, and performance in global software engineering" <https://onlinelibrary.wiley.com/doi/10.1002/smr.2600>
:   The authors carried out a systematic mapping of 118 published studies dealing with stress, motivation, and performance in global software engineering. The summary didn't have any particular surprises, but I've bookmarked a bunch of references to chase up.

Kritikos & Stamelos 2023: "A resilience-based framework for assessing the evolution of open source software projects" <https://onlinelibrary.wiley.com/doi/10.1002/smr.2597>
:   The authors adapt a city resilience framework from urban studies to assess the resilience of open source software projects. I don't know nearly enough to judge the results, but it's an interesting idea.

Grabinger et al 2023: "On the perception of graph layouts" <https://onlinelibrary.wiley.com/doi/10.1002/smr.2599>
:   uses eye tracking to explore how programmers look at graphs (which in turn has implications for how we ought to lay them out)

Deiner & Fraser 2023: "NuzzleBug: Debugging Block-Based Programs in Scratch" <https://arxiv.org/abs/2309.14465>
:   "NuzzleBug is an interrogative debugger [for Scratch] that enables to ask questions about executions and provides answers explaining the behavior in question." cool tool - I don't know if I'm ever going to get to teach kids again, but if I do, I want to give this a try.

Calefato et al 2023: "A Lot of Talk and a Badge: An Exploratory Analysis of Personal Achievements in GitHub" <https://arxiv.org/abs/2303.14702>
:   (1) Most developers have at least a badge, but an increasing number of users choose to keep their profile private and opt out of displaying badges. (2) Badges are generally poorly correlated with developers' timeliness and desire to collaborate. (3) Except for the Starstruck badge (reflecting the number of followers), badges' introduction does not have an effect.

Cheong et al 2023: "Ethical Considerations Towards Protestware" <https://arxiv.org/abs/2306.10019>
:   "Using different frameworks commonly used in AI ethics, we illustrate how an open-source maintainer's decision to protest is influenced by different stakeholders (viz., their membership in the OSS community, their personal views, financial motivations, social status, and moral viewpoints), making protestware a multifaceted and intricate matter."

Winter et al 2023: "Error Propagation Analysis for Multithreaded Programs: An Empirical Approach" <https://arxiv.org/abs/2312.16791>
:   Looks at how well automatically-inferred invariants in programs can be used in lieu of fault-free runs of multithreaded programs for error propagation analysis.

Hajari et al 2023: "Factoring Expertise, Workload, and Turnover into Code Review Recommendation" <https://arxiv.org/abs/2312.17236>
:   Looks at ways of recommending reviewers to mitigate loss of knowledge resulting from developer turnover.

Chen et al 2023: "Why Not Mitigate Vulnerabilities in Helm Charts?" <https://arxiv.org/abs/2312.15350>
:   "We conduct a mixed-methods study on 11,035 Helm Charts affected by 10,982 fixable vulnerabilities…the complexity of a Chart correlates with the number of vulnerabilities, and the official Charts do not contain fewer vulnerabilities compared to unofficial Charts…The use of automated [mitigation] strategies is low as automation has…a high number of false positives…"

Florath & Kiraly 2023: "LLM Interactive Optimization of Open Source Python Libraries-Case Studies and Generalization." <https://arxiv.org/abs/2312.14949>
:   "We find that contemporary LLMs… are surprisingly adept at optimizing energy and compute efficiency. However, this is only the case…with a human expert in the loop…Nonetheless, we were surprised by how few iterations were required to achieve substantial performance improvements that were not obvious to the expert in the loop."

Guenes et al 2023: "Impostor Phenomenon in Software Engineers" <https://arxiv.org/abs/2312.03966>
:   Finds that 52.7% of software engineers experience frequent to intense levels of impostor phenomenon, that women suffer at a significantly higher proportion (60.6%) than men (48.8%), and more frequent impostor feelings in Asian (67.9%) and Black (65.1%) than in White (50.0%) software engineers."

Gao et al 2023: '"Add more config detail": A Taxonomy of Installation Instruction Changes'. <https://arxiv.org/abs/2312.03250>
:   Having every student team in an undergrad software engineering class try to install and run every other team's software using only the instructions in the latter's README would be an interesting exercise :-)

Dinh et al 2023: "Large Language Models of Code Fail at Completing Code with Potential Bugs" <https://arxiv.org/abs/2306.03438>
:   Finds that "…the presence of potential bugs significantly degrades the generation performance of LLMs."

Li et al 2023: "Exploring Multi-Programming-Language Commits and Their Impacts on Software Quality: An Empirical Study on Apache Projects" <https://arxiv.org/abs/2311.08424>
:   Finds, among other things, that issues in multi-programming-language commits take significantly longer to be resolved and introduce more bugs than commits in a single programming language. As much as I like Python, I gotta say, TypeScript front and back is looking pretty compelling…

Sajadi et al 2023: "Interpersonal Trust in OSS: Exploring Dimensions of Trust in GitHub Pull Requests" <https://arxiv.org/abs/2311.04767v1>
:   The authors investigate various dimensions of trust to identify the ways trusting behavior can be observed in OSS, then sample a set of 100 GitHub pull requests from Apache Software Foundation projects, to analyze and demonstrate how each dimension of trust can be exhibited. I think handbooks for software engineering teams have to include ideas like these to be useful.

Saavedra et al 2023: "GitBug-Actions: Building Reproducible Bug-Fix Benchmarks with GitHub Actions" <https://arxiv.org/abs/2310.15642>
:   A neat idea-the authors mine GitHub Actions to detect bug fixes, then use that data to build a benchmark suite for automatic program repair and fault localization tools.

Butler et al 2023: "Objectives and Key Results in Software Teams: Challenges, Opportunities and Impact on Development" <https://arxiv.org/abs/2311.00236>
:   Finds (among other things) that "…tracking, measuring and setting goals is hard work, regardless of tools used. Middle management seems to be a critical component of the translation of lofty goals to actionable work items."

Feldman et al 2023: "On the Relationship between Code Verifiability and Understandability" <https://arxiv.org/abs/2310.20160>
:   "Proponents of software verification have argued that simpler code is easier to verify…We empirically validate this by comparing the number of warnings produced by four verification tools on 211 snippets of Java code with 20 metrics of code comprehensibility from human subjects… Our experiments…show a small correlation (r = 0.23) between understandability and verifiability."

Narayanan et al 2023: "Diversity in Software Engineering Conferences and Journals" <https://arxiv.org/abs/2310.16132>
:   Some software engineering conferences and journals are slowly becoming more inclusive ethnically, but all of the ones studied have become worse on gender.

Yan et al 2023: "GitHub OSS Governance File Dataset" <https://arxiv.org/abs/2304.00460>
:   presents a dataset of 710 GitHub-hosted OSS projects with explicit governance description files. Lots of useful here...

Peng et al 2023: "Less is More? An Empirical Study on Configuration Issues in Python PyPI Ecosystem" <https://arxiv.org/abs/2310.12598>
:   Describes a source-level checker for Python configuration issues that seems to be a significant advance over previous approaches. Packaging remains Python's biggest sore spot; it might be too late to fix it, but work like this might make it hurt less.

Wyrich 2023: "Source Code Comprehension: A Contemporary Definition and Conceptual Model for Empirical Investigation" <https://arxiv.org/abs/2310.11301>
:   What we mean by "understanding a program" has changed significantly over 50 years; this paper traces how and why (and is relevant to LLMs in lots of ways).

Di Cosmo & Zacchiroli 2023: "The Software Heritage Open Science Ecosystem" <https://arxiv.org/abs/2310.10295>
:   describes an incredibly useful resource for empirical studies of software that is itself a pretty major piece of engineering.

Huang et al 2023: "Detecting and Fixing Violations of Modification Terms in Open Source Licenses during Forking" <https://arxiv.org/abs/2310.07991>
:   Empirically characterizes modification terms in 47 open source licenses, then builds a tool to detect and fix violations of their notification requirements.

Nitin et al 2023: "Yuga: Automatically Detecting Lifetime Annotation Bugs in the Rust Language" <https://arxiv.org/abs/2310.08507>
:   From the abstract: "Yuga successfully detects bugs with good precision on these datasets, and we make the code and datasets publicly available for review." 

Ye et al 2023: "PreciseBugCollector: Extensible, Executable and Precise Bug-fix Collection" <https://arxiv.org/abs/2309.06229>
:   From the abstract: "Bug datasets are vital for enabling deep learning techniques to address software maintenance tasks related to bugs. However, existing bug datasets…are either small-scale but precise…or large-scale but imprecise… In this paper, we introduce PreciseBugCollector, a precise, multi-language bug collection approach that overcomes these two limitations."

Fu et al 2023: "Security Weaknesses of Copilot Generated Code in GitHub" <https://arxiv.org/abs/2310.02059>
:   Finds (1) 35.8% of Copilot generated code snippets contain CWEs, (2) the security weaknesses are diverse and related to 42 different CWEs, in which CWE-78: OS Command Injection, CWE-330: Use of Insufficiently Random Values, and CWE-703: Improper Check or Handling of Exceptional Conditions occurred the most frequently, and (3) 11 of those belong to the currently recognized 2022 CWE Top-25.

Huang et al 2023: "Bias Assessment and Mitigation in LLM-based Code Generation" <https://arxiv.org/abs/2309.14345>
:   Looks at the degree to which different prompts to nine different LLM-based code generators produce answers biased on age, race, sex, gender, etc.

Melegati & Guera 2023: "DAnTE: a taxonomy for the automation degree of software engineering tasks" <https://arxiv.org/abs/2309.14903>
:   Describes several levels of automation in software engineering, then uses that classification scheme to try to figure out where LLMs might be of use.

Casseau et al 2023: "MOON: Assisting Students in Completing Educational Notebook Scenarios" <https://arxiv.org/abs/2309.16201>
:   Presents a mini-language for teachers using Jupyter notebooks that enables them to formalize the expected usage of those notebooks.

Uyaguari et al 2024: "Relevant information in TDD experiment reporting" <https://arxiv.org/abs/2406.06405>
:   Studies of test-driven development exemplify both the promise of empirical software engineering research (does this widely-advocated technique actually make a difference?) and the field's shortcomings (many published studies are shaky, and few practitioners know they exist). Careful, cautious, incremental papers like this won't make Hacker News, but are essential precisely because of that. 

Tan et al 2024: "How to Gain Commit Rights in Modern Top Open Source Communities?" <https://arxiv.org/abs/2405.01803>
:   Constructs a taxonomy of committer qualifications with 26 codes categorized into nine themes.

Sun et al 2024: "AI Coders Are Among Us: Rethinking Programming Language Grammar Towards Efficient Code Generation" <https://arxiv.org/abs/2404.16333>
:   Designs a new grammar for Python that maintains the same AST for backward compatibility but reduces token usage for LLMs. I'm still deeply ambivalent about LLMs for coding, but I think we're going to see a lot more of pre-existing tools being reshaped so that they work better.

Forward et al 2024: "Super Mario in the Pernicious Kingdoms: Classifying Glitches in Old Games" <https://arxiv.org/abs/2404.14870>
:   This fun little paper uses a simple taxonomy of security errors to categorize glitches in Super Mario games. It won't change your life, but it was a fun read.

Molléri 2024: "Who's Actually Being Studied? A Call for Population Analysis in Software Engineering Research" <https://arxiv.org/abs/2404.15093>
:   This short paper highlights shortcomings in the way empirical software engineering studies choose their subjects and then over-generalize their results.

Salerno et al 2024: "Open Source Software Development Tool Installation: Challenges and Strategies For Novice Developers" <https://arxiv.org/abs/2404.14637>
:   In my experience, getting started is the biggest obstacle most people face with new software tools (open or otherwise); I hope work like this will help change that.

Meng et al 2024: "Program Environment Fuzzing" <https://arxiv.org/abs/2404.13951>
:   This is cool: "record all observed environmental interactions at the kernel/user-mode boundary in the form of system calls. Next, we replay the program under the original recorded interactions, but this time with selective mutations applied, in order to get the effect of different program environments." The authors found 33 zero-day bugs and 14 CVEs were assigned.

de Souza Santos et al 2024: "Exploring Hybrid Work Realities: A Case Study with Software Professionals From Underrepresented Groups" <https://arxiv.org/abs/2404.13462>
:   "we analyzed the experiences of neurodivergents, LGBTQIA+ individuals, and people with disabilities…Hybrid work is preferred by software professionals from underrepresented groups in the post-pandemic era. Advantages include improved focus at home, personalized work setups, and accommodation for health treatments."

Patrick et al 2024: "The Code the World Depends On: A First Look at Technology Makers' Open Source Software Dependencies" <https://arxiv.org/abs/2404.11763>
:   openssl and zlib are at the top of the rankings; I was surprised that telecoms was so low when results were analyzed by industry sector (table 2).

McCormack et al 2024: "A Study of Undefined Behavior Across Foreign Function Boundaries in Rust Libraries" <https://arxiv.org/abs/2404.11671>
:   "Most of these errors were caused by incompatible aliasing and initialization patterns, incorrect foreign function bindings, and invalid type conversion. The majority of aliasing violations were caused by unsound operations in Rust, but they occurred in foreign code."

Murphy-Hill et al 2024: "GenderMag Improves Discoverability in the Field, Especially for Women" <https://cmustrudel.github.io/papers/icse24gendermag.pdf>
:   "… by combining self-reported gender data from tens of thousands of users…with software logs gathered over a five-year period, we show that GenderMag helped a team at Google (a) correctly identify discoverability as a usability barrier more likely to affect women than men, and (b) increase discoverability by 2.4x while also achieving gender parity."

Trinkenreich et al 2024: "Unraveling the Drivers of Sense of Belonging in Software Delivery Teams" <https://www.ime.usp.br/~gerosa/papers/ICSE_2024___Belonging.pdf>
:   This one looks really interesting, but I'm going to wait until I'm less feverish before trying to understand its statistical methods.

Etemadi et al 2024: "Augmenting Diffs With Runtime Information" <https://arxiv.org/abs/2212.11077>
:   This paper presents a tool that compares the program states of old and new versions of code in order to identify unique variable values and adds that to the source code diff to help developers understand the impact of changes.

El Haji et al 2024: "Using GitHub Copilot for Test Generation in Python" <https://carolin-brandt.de/publications/elhaji-ast24.pdf>
:   "…within an existing test suite, approximately 45.28% of the tests generated by Copilot are passing tests; 54.72% of generated tests are failing, broken, or empty tests. Furthermore, if we generate tests using Copilot without an existing test suite in place, we observe that 92.45% of the tests are failing, broken, or empty tests."

Jin et al 2024: "Impact of Extensions on Browser Performance: An Empirical Study on Google Chrome" <https://arxiv.org/abs/2404.06827>
:   The most interesting thing in this paper for me was the authors' use of energy consumption as a metric on an equal footing with page load time.

Hyrynsalmi et al 2024: "Bridging Gaps, Building Futures: Advancing Software Developer Diversity and Inclusion Through Future-Oriented Research" <https://arxiv.org/abs/2404.07142>
:   "we present insights from SE researchers and practitioners on challenges and solutions regarding diversity and inclusion in SE. Based on these findings, we share potential utopian and dystopian visions of the future and provide future research directions and implications for academia and industry"

Osborne 2024: "Public-private funding models in open source software development: A case study on scikit-learn" <https://arxiv.org/abs/2404.06484>
:   A useful exploration of an open source success story that will be of interest to anyone trying to make their own OS project financially sustainable.

Storey et al 2024: "Guidelines for Using Mixed and Multi Methods Research in Software Engineering" <https://arxiv.org/abs/2404.06011A>
:   useful starting point for people like me who want to understand where empirical findings come from and how to get answers ourselves.

Fan et al 2024: "The Impact of Sanctions on GitHub Developers and Activities" <https://arxiv.org/abs/2404.05489>
:   "In 2019, GitHub restricted access to certain services for users in specific locations but rolled back these restrictions for some communities (e.g., the Iranian community) in 2021. We conducted a large-scale empirical study, collecting approximately 156 thousand user profiles and their 41 million activity points from 2008 to 2022, to understand the response of developers."

Ma et al 2024: "How to Teach Programming in the AI Era? Using LLMs as a Teachable Agent for Debugging" <https://arxiv.org/abs/2310.05292>
:   "We introduce a novel system to facilitate deliberate practice on debugging, where human novices play the role of Teaching Assistants and help LLM-powered teachable agents debug code…students focus on hypothesizing the cause of code errors, while adjacent skills like code completion are offloaded to LLM-agents."

Assad et al 2024: "Can My Microservice Tolerate an Unreliable Database? Resilience Testing with Fault Injection and Visualization" <https://arxiv.org/abs/2404.01886>
:   Describes a tool that systematically simulates database disruptions for testing both SQL and NoSQL databases.

Jovanovic & Sullivan 2024: "Right or Wrong-Understanding How Novice Users Write Software Models" <https://arxiv.org/abs/2402.06624>
:   Presents an empirical study of over 97,000 models written by novice users trying to learn Alloy and analyzes how novices write both correct and incorrect models.

Ben Braiek & Khomh 2024: "Machine Learning Robustness: A Primer" <https://arxiv.org/abs/2404.00897>
:   A chapter of a forthcoming book that provides an overview of what makes ML systems stable and reliable.

Lee et al 2024: "Towards Optimizing Performance-Resource Trade-Off for Serverless Functions" <https://arxiv.org/abs/2403.17574>
:   We propose the first differentiated scheduler for runtime cold start mitigation by optimizing serverless function provision. Experiments demonstrate success in optimizing serverless function provision: reducing the 75th-percentile cold start rates by 49.77% and the wasted memory time by 56.43%, compared to the state-of-the-art.

Rahman et al 2024: "Characterizing Dependency Update Practice of NPM, PyPI and Cargo Packages" <https://arxiv.org/abs/2403.17382>
:   We find that PyPI packages update dependencies faster than NPM and Cargo. Conversely, Cargo packages update their vulnerable dependencies faster than NPM and PyPI.

Gunatilake et al 2024: "Enablers and Barriers of Empathy in Software Developer and User Interactions: A Mixed Methods Case Study" <https://dl.acm.org/doi/10.1145/3641849>
:   Explores things that make developers *not* care about users.

Sülün et al 2024: "An Empirical Analysis of Issue Templates Usage in Large-Scale Projects on GitHub" <https://dl.acm.org/doi/10.1145/3643673>
:   Finds extensive usage of templates in 99 of the 100 surveyed projects, with a growing preference for YAML templates; projects with a template have reduced resolution time (381.02 days to 103.18 days) and reduced issue comment count (4.95 to 4.32) that those without.

Nam et al 2024: "Understanding Documentation Use Through Log Analysis: An Exploratory Case Study of Four Cloud Services" <https://arxiv.org/abs/2310.10817>
:   " By analyzing page-view logs for over 100,000 users…we show that which documentation pages people visit often correlates with user characteristics such as past experience with the specific product, on the one hand, and with future adoption of the API on the other hand."

Stray et al 2024: "The Agile Coach Role: Coaching for Agile Performance Impact" <https://arxiv.org/abs/2010.15738>
:   Reports results from semi-structured interviews with 19 agile coaches at 10 different companies. No big surprises, but it's nice to see this increasingly influential role put under the microscope.

Sesari et al 2024: "Understanding Fairness in Software Engineering: Insights from Stack Exchange" <https://arxiv.org/abs/2402.19038>
:   "The majority of fairness discussions revolve around the topic of income… Further…while not discussed as often, discussions on fairness in recruitment tend to receive the highest number of views and scores."

da Gião et al 2024: "Chronicles of CI/CD: A Deep Dive into its Usage Over Time" <https://arxiv.org/abs/2402.17588>
:   Usage of CI/CD is tied to language (which may reflect developer age cohorts), and a surprising number of projects use multiple CI/CD technologies.

Druskat et al 2024: "Don't mention it: An approach to assess challenges to using software mentions for citation and discoverability research" <https://arxiv.org/abs/2402.14602>
:   Linking is poor and inconsistent; what makes this even more depressing is that _this_ is the data AI models are being trained on…

Ehsani et al 2024: "Incivility in Open Source Projects" <https://preethac.github.io/files/MSR24_Incivility_Dataset.pdf>
:   Presents a dataset of 404 locked GitHub issue discussion threads and 5961 individual comments from 213 OSS projects. "Bitter frustration", "Impatience", and "Mocking" are the most prevalent features in the dataset; the most common triggers, targets, and consequences of incivility include "Failed use of tool/code or error messages", "People", and "Discontinued further discussion", respectively.

Islam et al 2024: "Characterizing Python Library Migrations" <https://arxiv.org/abs/2207.01124>
:   The authors manually label 3096 migration-related changes in 335 Python library migrations from 311 repositories [and] derive a taxonomy for migration-related changes. Among other things, they find that 40% of library pairs have API mappings that involve non-function program elements, while most library migration techniques assume function calls from the source will map into function calls from the target.

Erni et al 2024: "SBFT Tool Competition 2024 -- Python Test Case Generation Track" <https://arxiv.org/abs/2401.15189>
:   Reports a head-to-head comparison of four Python test case generators (UTBotPython, Klara, Hypothesis Ghostwriter, and Pynguin) and describes the challenges of running such experiments.

Schorlemmer et al 2024: "Signing in Four Public Software Package Registries: Quantity, Quality, and Influencing Factors" <https://arxiv.org/abs/2401.14635>
:   This paper looks at the nature of signed artifacts, current quantity and quality of signatures, and longitudinal trends in signing practices for Maven, PyPi, DockerHub, and HuggingFace.

Franke et al 2024: "A First Look at the General Data Protection Regulation (GDPR) in Open-Source Software" <https://arxiv.org/abs/2401.14629>:
:   Reports a survey of 47 open source developers' experience with GDPR compliance.

Zhang et al 2024: "Machine Learning Systems are Bloated and Vulnerable" <https://arxiv.org/abs/2212.09437>
:   "We analyze and quantify bloat in machine learning containers… Through experimentation with 15 machine learning containers from TensorFlow, PyTorch, and Nvidia, we show that bloat accounts for up to 80% of machine learning container sizes, increasing container provisioning times by up to 370% and exacerbating vulnerabilities by up to 99%."

Zhang et al 2024: "How Are Paid and Volunteer Open Source Developers Different? A Study of the Rust Project" <https://arxiv.org/abs/2401.13940>
:   "We find that core paid developers tend to contribute more frequently; commits contributed by one-time paid developers have bigger sizes; peripheral paid developers implement more features; and being paid plays a positive role in becoming a long-term contributor. We also find that volunteers do have some prejudices against paid developers."

Birillo et al 2024: "IDEs as Interactive Learning Platforms" <https://arxiv.org/abs/2401.14284>
:   Describes a plugin for JetBrains IDEs that offers the usual suspects (course outline, multiple choice questions, run-and-check) inside the IDE. Doesn't appear to drive the IDE to (for example) show learners how to use a breakpointing debugger or the refactoring tools, and doesn't appear to have any support for lesson discovery.

Champion & Mako Hill 2024: "Sources of Underproduction in Open Source Software" <https://arxiv.org/abs/2401.11281>
:   Open source software is often underproduced: its relative quality is lower than its relative importance. This paper examines underproduction in Debian. It finds that software age and programming language age are partly responsible, but the association is weaker in older languages. Also, more contributors is associated with higher underproduction risk, but maintainer turnover is not.

de Souza Santos and Gama 2024: "Hidden Populations in Software Engineering: Challenges, Lessons Learned, and Opportunities" <https://arxiv.org/abs/2401.09608>
:   This paper discusses the authors' experiences and lessons learned while conducting multiple studies involving hidden, marginalized, and underrepresented populations in software engineering.

Malviya-Thakur and Mockus 2024: "The Role of Data Filtering in Open Source Software Ranking and Selection" <https://arxiv.org/abs/2401.10136>
:   Most projects study a subset of public open source projects, but how does subsetting affect findings? This paper randomly samples 100K repositories and uses multiple regression to model the number of stars based on tseveral fcators. It finds filtering significantly alters results, and recommends using either complete data or stratified sampling to avoid bias.

Tiwari et al 2024: "With Great Humor Comes Great Developer Engagement" <https://arxiv.org/abs/2312.01680>
:   "We collect…data about humorous elements present in three significant, real-world software projects… [and] receive unique insights from 125 developers. Our analysis…highlights the prevalence of humor in software… When practiced responsibly, humor increases developer engagement… [S]oftware tests and documentation are the best locations in code to practice humor."

Amit et al 2024: "Which Code Smells are Worth Chasing?" <https://arxiv.org/abs/2103.01861>
:   "We evaluated the smells in 31,687 Java files from 677 GitHub repositories…We measured the influence of smells on four metrics for quality, productivity, and bug detection efficiency. Out of 151 code smells computed by the CheckStyle smell detector, less than 20% were found to be potentially causal, and only a handful are rather robust."

Madugalla et al 2024: "Engineering Adaptive Information Graphics for Disabled Communities: A Case Study with Public Space Indoor Maps" <https://arxiv.org/abs/2401.05659>
:   "Our research [develops] a framework that generates adaptive and accessible information graphics for multiple disabilities. Uniquely, the approach also serves people with multiple simultaneous disabilities…people with low vision, colour blindness, dyslexia and mobility impairment."

Wang & Lopez Moreno 2024: "Version Control of Speaker Recognition Systems" <https://arxiv.org/abs/2007.12069>
:   This paper discusses the practical engineering challenges of version control of models and user profiles based on strategies for speaker recognition systems at Google. These strategies are categorized into device-side deployment, server-side deployment, and hybrid deployment and compared using SpeakerVerSim, a Python simulation framework. 

Boteju et al 2024: "Demystifying Privacy Enhancing Technologies Through the Lens of Software Developers" <https://arxiv.org/abs/2401.00879>
:   This paper reviews 39 studies of developers' privacy-enhancing practices, from pseudonymisation and onion routing to zero-knowledge proofs. I've only ever implemented one of the techniques they look at in a 40-year career.

Baltes & Ralph 2024: "Teaching Literature Reviewing for Software Engineering Research" <https://arxiv.org/abs/2406.08369> and Treude 2024: "Qualitative Data Analysis in Software Engineering: Techniques and Teaching Insights" <https://arxiv.org/abs/2406.08228>
:   I wish I'd had these 15 years ago when I had graduate students.

Straubinger et al 2024: "Acknowledging Good Java Code with Code Perfumes" <https://arxiv.org/abs/2406.16348>
:   Instead of a tool that complains about code smells, the authors use one that praises things students have done well. "Our evaluation shows…programs with more code perfume instances tend to have better functionality and readability [and] students who incorporate more code perfumes tend to achieve higher grades. Thus, code perfumes serve as a valuable tool to acknowledge learners' successes…"

Syukron et al 2024: "A Comprehensive Study of Disaster Support Mobile Apps" <https://arxiv.org/abs/2407.08145>
:   "We identified 13 key features in these apps and categorised them in to the 4 stages of disaster life cycle. We provide a set of practical recommendations for future disaster app developers."

Castor 2024: "Estimating the Energy Footprint of Software Systems: a Primer" <https://arxiv.org/abs/2407.11611>
:   "We talk about how the energy footprint of a software system can be estimated to support Green Software Development. Our focus is on general concepts and approaches and not on specific tools, although we do refer to some of them to make explanations more concrete. This document aims to be a starting point for researchers who want to start conducting work in this area."

Gordillo & López-Fernández 2024: "Are Educational Escape Rooms More Effective Than Traditional Lectures for Teaching Software Engineering? A Randomized Controlled Trial" <https://arxiv.org/abs/2407.12355>
:   "…students who learned software modeling through the educational escape room had very positive perceptions toward this activity, significantly increased their knowledge, and outperformed those students who learned through a traditional lecture in terms of knowledge acquisition."

Brown & Cusati 2024: "Exploring the Evidence-Based Beliefs and Behaviors of LLM-Based Programming Assistants" <https://arxiv.org/abs/2407.13900>
:   "We investigate 17 evidence-based claims by empirical SE research across five LLM-based programming assistants. Our findings show that [they] have ambiguous beliefs regarding research claims, lack credible evidence to support responses, and are incapable of adopting practices demonstrated by empirical SE research to support development tasks."

Shaw & Petre 2024: "Design Spaces and How Software Designers Use Them: a sampler" <https://arxiv.org/abs/2407.18502>
:   Two of my favorite software engineering researchers present, "…a sampling of what designers, especially software designers, mean when they say "design space" and provide examples of the roles their design spaces serve in their design activity."

Frattini et al 2024: "Crossover Designs in Software Engineering Experiments: Review of the State of Analysis" <https://arxiv.org/abs/2408.07594>
:   "…despite the explicit guidelines, only 29.5% of all threats to validity were addressed properly."

Zhong et al 2024: "An Empirical Study on Package-Level Deprecation in Python Ecosystem" <https://arxiv.org/abs/2408.10327>
:   "75.4% of inactive package developers have no intention of releasing deprecation declarations for various reasons, while 89.5% of users express a desire to be notified about the deprecation"

Sáinz-Pardo Díaz & López García 2024: "An Open Source Python Library for Anonymizing Sensitive Data" <https://arxiv.org/abs/2408.10766> (package at <https://pypi.org/project/anjana/>)
:   I'm not qualified to assess their statistics, but I'm grateful to see work like this.

Bhatia et al 2024: "Data Quality Antipatterns for Software Analytics" <https://arxiv.org/abs/2408.12560>
:   "We identified 8 types and 14 sub-types of ML-specific data quality antipatterns  [and] conducted experiments to determine the prevalence of these antipatterns, assess how cleaning order affects model performance, evaluate the impact of antipattern removal on performance, and examine the consistency of interpretation from models built with different antipatterns."

Aranda et al 2024: "Effect of Requirements Analyst Experience on Elicitation Effectiveness" <https://arxiv.org/abs/2408.12538>
:   "In unfamiliar domains, interview, requirements, development, and professional experience does not influence analyst effectiveness. In familiar domains, effectiveness varies depending on the type of experience. Interview experience has a strong positive effect, whereas professional experience has a moderate negative effect."

Guégain et al 2024: "Exploring Performance Trade-offs in JHipster" <https://arxiv.org/abs/2409.16480>
:   Analyzes the ways in which different configuration settings in a Java full-stack web platform affect its performance.

Beau and Crabbé 2024: "CodeInsight: A Curated Dataset of Practical Coding Solutions from Stack Overflow" <https://arxiv.org/abs/2409.16819>
:   Describes a curated set of 3400 examples of Python code that can be used to fine-tune and evaluate generative models (available online at <https://github.com/NathanaelBeau/CodeInsight>).

Fan et al 2024: "Developer Reactions to Protestware in Open Source Software: The cases of color.js and es5.ext" <https://arxiv.org/abs/2409.15674>
:   An in-depth analysis of how open source communities reacted to two specific instances of software-as-protest.

Nierstrasz and Girba 2024: "Moldable Development Patterns" <https://arxiv.org/abs/2409.18811>
:   Explores a better world programmers could have.

Amjad et al 2024: "Accessibility Issues in Ad-Driven Web Applications" <https://arxiv.org/abs/2409.18590>
:   67% of websites experience increased accessibility violations due to ads; what's worse, user-identifiable data is collected on 94% of websites through interactions that people using disability aids require.

Gorostidi et al 2024: "On the Creation of Representative Samples of Software Repositories" <https://arxiv.org/abs/2410.00639>
:   We present a methodology for creating representative samples of software repositories, where such representativeness is properly aligned with both the characteristics of the population of repositories and the requirements of the empirical study.

Casanueva et al 2024: "The Impact of the COVID-19 Pandemic on Women's Contribution to Public Code" <https://arxiv.org/abs/2410.01454>
:   Findings show that the COVID-19 pandemic has disproportionately impacted women's ability to contribute to the development of public code, relatively to men. Further, our observations of specific contributor subgroups indicate that COVID-19 particularly affected women hobbyists…

Sesari et al 2024: "It is Giving Major Satisfaction" <https://arxiv.org/abs/2410.02482>
:   …distributive, procedural, interpersonal, and informational [fairness] significantly affect…overall job satisfaction and satisfaction with job security…interpersonal fairness has the biggest impact, being more than twice as influential on overall job satisfaction. The relationship …is notably stronger for female, ethnically underrepresented, less experienced practitioners, and those with work limitations.

Olson et al 2024: "Crossing Margins: Intersectional Users' Ethical Concerns about Software" <https://arxiv.org/abs/2410.08090>
:   Worth reading for the methodology as well as the findings - makes me think yet again about how hard it would be to put together an undergrad course on empirical methods in software engineering, and how valuable such a course would be.

Schesh et al 2024: "Evaluation of Version Control Merge Tools" <https://arxiv.org/abs/2410.09934>
:   I've wanted usable diff-and-merge tools for non-textual files for decades; hopefully this systematic evaluation of alternatives for text files will be a step in that direction.

Birillo et al 2024: "One Step at a Time: Combining LLMs and Static Analysis to Generate Next-Step Hints for Programming Tasks" <https://arxiv.org/abs/2410.09268>
:   Computing ed researchers have been studying the value of labeled subgoals for years; this paper looks at how well AI tools can generate them on the fly to help novices take their next step.

Dorner et al 2024: "The Upper Bound of Information Diffusion in Code Review" <https://arxiv.org/abs/2306.08980>
:   "…code review participants…can spread information to between 72% and 85% of all…participants within four weeks; for large…systems, we found…about 11000 reachable participants…information can spread between two participants in code review in less than five hops and less than five days."

Xavier 2024: "An evidence-based and critical analysis of the Fediverse decentralization promises" <https://arxiv.org/abs/2408.15383>
:   "Our findings suggest that Fediverse will face significant challenges in fulfilling its decentralization promises, potentially hindering its ability to positively impact the social Web on a large scale."

Spinellis et al 2024: "Broken Windows: Exploring the Applicability of a Controversial Theory on Code Quality" <https://arxiv.org/abs/2410.13480>
:   "Our results show that history matters, that developers behave differently depending on some aspects of the code quality they encounter, and that programming style inconsistency is not necessarily related to structural qualities."

Obi et al 2024: "Identifying Factors Contributing to Bad Days for Software Developers: A Mixed Methods Study" <https://arxiv.org/abs/2410.18379>
:   The ranked results in Figures 4 and 6 aren't surprising, but as is often the case, different rankings wouldn't have been surprising either - that's the value of actually doing these studies.

Butler et al 2024: "Dear Diary: A randomized controlled trial of Generative AI coding tools in the workplace" <https://arxiv.org/abs/2410.18334>
:   "...the introduction and sustained use of generative AI coding tools significantly increases developers' perceptions of these tools as both useful and enjoyable. However, developers' views on the trustworthiness of AI generated code remained unchanged. We also discovered unexpected uses of these tools, such as replacing web searches and fostering creative ideation."

Osborne et al 2024: "Characterising Open Source Co-opetition in Company-hosted Open Source Software Projects" <https://arxiv.org/abs/2410.18241>
:   "while [these three] projects exhibit similar code authorship patterns between host and external companies (80%/20% of commits), collaborations are structured differently (e.g., decentralised vs. hub-and-spoke networks)… Third, single-vendor governance creates a power imbalance that influences open source co-opetition practices and possibilities…"

Perez et al 2024: "Software Frugality in an Accelerating World: the Case of Continuous Integration" <https://arxiv.org/abs/2410.15816>
:   "the average…energy cost of a [CI] pipeline is relatively low, at 10 Wh. However, due to repeated invocations of these pipelines…the aggregated energy consumption cost per project is high, averaging 22 kWh [and] the average aggregated CO2 emissions are significant, averaging 10.5 kg [which is] akin to the emissions produced by driving approximately 100 kilometers in a typical European car."

Foster 2024: "The New Dynamics of Open Source: Relicensing, Forks, & Community Impact" <https://arxiv.org/abs/2411.04739>
:   "The research indicates that the forks resulting from these relicensing events have more organizational diversity than the original projects, especially when the forks are created under a neutral foundation, like the Linux Foundation, rather than by a single company."

Fang et al 2024: "Weak Ties Explain Open Source Innovation" <https://arxiv.org/abs/2411.05646>
:   "…weak ties (reflecting low-intensity, infrequent interactions) act as bridges and connect people to different social circles…do [they] facilitate creativity in software in similar ways?" This paper's answer is "yes", and that "the diversity of projects in which developers engage correlates positively with [fugure] innovativeness…whereas the volume of interactions exerts minimal influence."

Borysenkov et al 2024: "Analyzing Logs of Large-Scale Software Systems using Time Curves Visualization" <https://arxiv.org/abs/2411.05533>
:   I don't know nearly enough about monitoring distributed systems to know how useful this is-I'd welcome comments from others who do after reading the paper.

Brown et al 2024: "Measuring Software Innovation with Open Source Software Development Data" <https://arxiv.org/abs/2411.05087>
:   "We examine dependency growth and release complexity among ~200,000 unique releases from 28,000 unique packages [in] JavaScript, Python, and Ruby over two years post-release… Major versions show differential, strong prediction of one-year lagged log change in dependencies [and] semantic versioning of OSS releases correlates with complexity and predict downstream adoption."

Zhang et al 2024: "Extracting Database Access-control Policies From Web Applications" <https://arxiv.org/abs/2411.11380>
:   Uses a concolic execution to explore execution paths in an application, consolidating their data queries in order to reverse engineer the actual access policy.

Cappendijk et al 2024: "Generating Energy-efficient code with LLMs" <https://arxiv.org/abs/2411.10599>
:   Finds that "no single optimization prompt consistently decreases energy consumption for the same LLM across the different Python code problems."

Vu et al 2024: "A Study of Malware Prevention in Linux Distributions" <https://arxiv.org/abs/2411.11017>
:   Found that only one Linux distribution actively scans for malware, and that open-source malware scanners are (in their words) underwhelming.

Ramos et al 2024: "Are Large Language Models Memorizing Bug Benchmarks?" <https://arxiv.org/abs/2411.13323>
:   "certain models, in particular codegen-multi, exhibit significant evidence of memorization in widely used benchmarks like Defects4J, while newer models trained on larger datasets like LLaMa 3.1 exhibit limited signs of leakage."

Mészáros & Wachs 2024: "The Dynamics of Innovation in Open Source Software Ecosystems" <https://arxiv.org/abs/2411.14894>
:   Analyzes library imports and pairs of imports across multiple languages and confirms Pareto distribution and sublinear growth. (As with much SE research, this is interesting but I'm not sure what to do with it…)

Nourry et al 2024: "Myth: The loss of core developers is a critical issue for OSS communities" <https://arxiv.org/abs/2412.00313>
:   "89% of studied projects have lost their core development team at least once…in 70% of cases, this happened in the first three years of the project… most projects rely on a single core developer [and] only 27% of projects that were abandoned were able to attract at least one new [core] developer." actually makes it sound like loss of core devs *is* an issue, not a myth…

Ruohonen et al 2024: "An Overview of Cyber Security Funding for Open Source Software" <https://arxiv.org/abs/2412.05887>
:   A brief look at who's funding what and why in open source security.

Felix de Sousa et al 2024: "Integrating Positionality Statements in Empirical Software Engineering Research" <https://arxiv.org/abs/2412.06567>
:   Social science researchers are routinely explicit about identities and experiences that might shape their work; this paper looks at the use of the practice in software engineering research.

Cui et al 2024: "Fearless unsafe. Safety Property is all you need" <https://arxiv.org/abs/2412.06251>
:   Categorizes the use of `unsafe` in Rust and looks at its impact on vulnerability exploits.

Vepsäläinen et al 2024: "Overview of Web Application Performance Optimization Techniques". <https://arxiv.org/abs/2412.07892>
:   A useful overview of techniques for making web apps faster; I've bookmarked a few of the things it mentions as "need to learn".

Saarimäki et al 2024: "Taxonomy of Software Log Smells" <https://arxiv.org/abs/2412.09284>
:   "[P]resents a taxonomy of ten log smells, describing several facets for each of them…reviews existing tools addressing some of these facets, highlighting the lack of tools addressing some log smells and identifying future research opportunities to close this gap."

Arya et al 2024: "The Software Documentor Mindset" <https://arxiv.org/abs/2412.09422>
:   Explores why people voluntarily create documentation for open source software projects, how they pick topics, and other related factors; none of the findings are particularly surprising in retrospect, but that's not the same as saying I could have predicted them.

Barba Roque et al 2024: "Unveiling the Energy Vampires: A Methodology for Debugging Software Energy Consumption" <https://arxiv.org/abs/2412.10063>
:   Presents an energy debugging methodology for identifying and isolating energy consumption hotspots in software systems. One finding: Redis uses 20% more power on Alpine than Ubuntu in some cases because of a difference in different C library implementations of memcpy.

Ayoola et al 2024: "User Personas Improve Social Sustainability by Encouraging Software Developers to Deprioritize Antisocial Features" <https://arxiv.org/abs/2412.10672>
:   Participants prioritized prosocial, neutral, and antisocial user stories… They received persona models, a stakeholder map, both, or neither… Those who received persona models gave…lower priorities to antisocial user stories…no significant difference was evident for prosocial user stories. The…stakeholder map was not significant.

Prather et al 2024: "Breaking the Programming Language Barrier" <https://arxiv.org/abs/2412.12800>
:   "We provide the first exploration of non-native English speakers prompting in their native languages (Arabic, Chinese, and Portuguese) to generate code to solve programming problems…students are able to successfully use their native language to solve programming problems, but not without some difficulty specifying programming terminology and concepts."

Anaraki et al 2024: "Managing Project Teams in an Online Class of 1000+ Students" <https://arxiv.org/abs/2412.11046>
:   "We discuss our approach of managing, evaluating, and providing constructive feedback to over 200 project teams, comprising 1000+ graduate students distributed globally, two professors, and 25+ teaching assistants." Based on 10 years of work at Georgia Tech; lots of hard-won experience here.

Matthews & Nagappan 2024: "Design choices made by LLM-based test generators prevent them from finding bugs" <https://arxiv.org/abs/2412.14137>
:   Shows that LLM-generated tests can fail to detect bugs and, more alarmingly, how their design can worsen the situation by validating bugs in the generated test suite and rejecting bug-revealing tests.

Popoola et al 2024: "What do Computing Interns Discuss Online? An Empirical Analysis of Reddit Posts" <https://arxiv.org/abs/2412.13296>
:   "…computing interns generally express a positive sentiment and the discussions were mostly related to academics, school admissions, professional career, entertainment activities, and social interactions."

He et al 2024: "4.5 Million (Suspected) Fake Stars in GitHub: A Growing Spiral of Popularity Contests, Scams, and Malware" <https://arxiv.org/abs/2412.13459>
:   (1) fake-star-related activities have surged since 2024; (2) user profiles characteristics of fake stargazers are not distinct from users but have abnormal activity patterns; (3) the majority are used to promote short-lived malware repos; (4) fake stars only have a promotion effect in the short term (i.e., less than two months).

Zhang et al 2022: "Corporate Dominance in Open Source Ecosystems: A Case Study of OpenStack" <https://dl.acm.org/doi/10.1145/3540250.3549117>
:   "We find evidence of company domination in >73% of the repositories in OpenStack…We identify five patterns of corporate dominance: Early incubation, Full-time hosting, Growing domination, Occasional domination, and Last remaining. We find that domination has a significantly negative relationship with the survival probability of OSS projects."

Dumanis et al: "From policy to practice: Lessons learned from an open science funding initiative" <https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1011626>
:   An interesting retrospect on the Aligning Science Across Parkinson's (ASAP) initiative with lessons for everyone involved in open science at scale.

Rosa et al: "Fixing Dockerfile Smells: An Empirical Study" <https://link.springer.com/article/10.1007/s10664-024-10471-7>
:   "We evaluated the survivability of Dockerfile smells from a total of 53,456 unique Dockerfiles…used a rule-based tool to automatically fix them… and submitted pull requests. Most developers pay more attention to changes aimed at improving the performance of Dockerfiles [and] are willing to accept fixes for the most common smells with some exceptions (e.g., missing version pinning)."

Barnes et al 2024: "Towards understanding barriers and mitigation strategies of software engineers with non-traditional educational and occupational backgrounds" <https://doi.org/10.1007/s10664-024-10493-1>
:   Explores and categorizes the challenges people without CS degrees face in tech, from restricted access to educational resources and lack of dedicated time to improve skills to age-related barriers.

Fallahzadeh et al 2024: "Contrasting Test Selection, Prioritization, and Batch Testing at Scale: Large-scale Empirical Study on 285 Million Test Results" <http://dx.doi.org/10.1007/s10664-024-10589-8>
:   A great example of what it looks like when people take the "engineering" part of "software engineering" seriously, this paper compares three different methods for managing very large test suites, looking at reduction in run times, how frequently the methods result in missed failures, and more.

Ghadesi et al 2024: "What Causes Exceptions in Machine Learning Applications?" <http://dx.doi.org/10.1007/s10664-024-10499-9>
:   Studies 11,449 stack traces from seven popular Python ML libraries on Stack Overflow and finds that questions with traces are more popular than those without, but are less likely to get accepted answers, then categorizes repeating patterns in the problems reported and questions answered.

Schantong et al 2024: "Toward a Theory on Programmer's Block Inspired by Writer's Block" <http://dx.doi.org/10.1007/s10664-024-10542-9>
:   Useful in its own right and a great example of the insights that in-depth qualitative research can achieve that no amount of statistical analysis could replicate.

Job & Hora 2024: "How and Why Developers Implement OS-Specific Tests" <http://dx.doi.org/10.1007/s10664-024-10571-4>
:   Among other things, the author finds that 56% of the 100 Python projects they studied have OS-specific tests, mostly targeting Windows, and that OS-specific tests are implemented mostly to overcome unavailable external resources, unsupported standard libraries, and flaky tests.

Gundersen et al 2024: "The Unreasonable Effectiveness of Open Science in AI: A Replication Study" <https://arxiv.org/abs/2412.17859>
:   "We performed a systematic replication study including 30 highly cited AI studies relying on original materials when available. The availability of code and data correlate strongly with reproducibility… Surprisingly, [w]hether the code is poorly documented, partially missing, or not versioned is not important for successful replication, as long as the code is shared."

Bano et al 2024: "What Does a Software Engineer Look Like? Exploring Societal Stereotypes in LLMs" <https://arxiv.org/abs/2501.03569>
:   "Our analysis reveals that both GPT-4 and Copilot prefer male and Caucasian profiles, particularly for senior roles, and favoured images featuring traits such as lighter skin tones, slimmer body types, and younger appearances."

De Souza Santos et al 2025: "Software Fairness Debt" <https://arxiv.org/abs/2405.02490>
:   Presents a useful categorization of ways in which software can be unfair or reinforce unfairness, synthesized from multiple sources.

Allen et al 2025: Ten simple rules for PIs to integrate Research Software Engineering into their research group" <https://arxiv.org/abs/2506.20217>.
:   Ten rules to help PIs who don't know where to start integrate research software engineering into their groups.

Bell et al 2025: "How do Software Engineering Candidates Prepare for Technical Interviews?" <https://arxiv.org/abs/2507.02068>.
:   A survey of 131 candidates finds they rarely practise technical interviews in authentic settings and that courses do little to prepare them, leaving them stressed and unprepared.

Cerqueira et al 2025: "Exploring Empathy in Software Engineering: Insights from a Grey Literature Analysis of Practitioners' Perspectives" <https://arxiv.org/abs/2507.05325>
:   Identifies toxic culture and excessive technical focus, and proposes a framework of practices and outcomes.

Christensen et al 2025: "Teaching Energy-Efficient Software—An Experience Report" <https://arxiv.org/abs/2504.19707>
:   Three universities report what they learned from teaching software energy consumption and give advice.

Daniel et al 2025: "Out of the Day Job: Perspectives of Industry Practitioners in Co-Design and Delivery of Software Engineering Courses" <http://dx.doi.org/10.1145/3724363.3729090>
:   A retro by practitioners who co-designed and delivered software engineering courses at Glasgow reports motivations, expectations, and recommendations.

Hidellaarachchi et al 2025: "The Role of Humour in Software Engineering—A Literature Review and Preliminary Taxonomy" <https://arxiv.org/abs/2507.03527>
:   A literature review builds a preliminary taxonomy of humour in SE.

Hoffmann and Majuntke 2025: "Green Metrics Tool: Measuring for fun and profit" <https://arxiv.org/abs/2506.23967>
:   A containerized framework for measuring software resource consumption across its life cycle.

Lamport 2025: "A Retrospective of Proving the Correctness of Multiprocess Programs" <http://dx.doi.org/10.1109/TSE.2024.3522038>
:   Lamport looks back at his classic 1977 paper.

Montes et al 2025: "The Factors Influencing Well-Being in Software Engineers: A Cross-Country Mixed-Method Study" <https://arxiv.org/abs/2504.01787>
:   Identifies personal, interpersonal, organizational, and task-related factors that sustain or undermine programmers' well-being.

Oliveira et al 2025: "Bugs in the Shadows: Static Detection of Faulty Python Refactoring" <https://arxiv.org/abs/2507.01103>
:   A static analysis of Python refactoring implementations found 29 bugs in 1152 attempts across four refactoring types; don't know if that's a lot or a little.

Pfleeger and Kitchenham 2025: "Evidence-Based Software Engineering Guidelines Revisited" <http://dx.doi.org/10.1109/TSE.2025.3526730>
:   Revisits their 2002 guidelines and argues new ones are needed.

Rochkind 2025: "A Retrospective on the Source Code Control System" <http://dx.doi.org/10.1109/TSE.2024.3524947>
:   Looks back 50(!) years after the invention of version control.

Straubinger et al 2025: "Sojourner under Sabotage: A Serious Testing and Debugging Game" <https://arxiv.org/abs/2504.19287>
:   A browser-based game debugging sabotaged spaceship components improved students' motivation, engagement, and testing skills.

Thakur et al 2025: "Scientific Open-Source Software Is Less Likely to Become Abandoned Than One Might Think! Lessons from Curating a Catalog of Maintained Scientific Software" <http://dx.doi.org/10.1145/3729369>
:   Finds that scientific open-source software is less likely to be abandoned than matched non-scientific projects; study was LLM based.

Vartziotis et al 2025: "Carbon Footprint Evaluation of Code Generation through LLM as a Service" <https://arxiv.org/abs/2504.01036>
:   Used Copilot to generate code and apply sustainability metrics to estimate the embodied and operational carbon footprints of LLM-assisted code generation.

Verwijs et al 2025: "Is It Safe To Learn And Share? On Psychological Safety and Social Learning in (Agile) Communities of Practice" <https://arxiv.org/abs/2507.01065>
:   Found psychological safety was lower in online Agile communities of practice, reducing people's intention to keep contributing.

Wang et al 2025: "Why do Machine Learning Notebooks Crash? An Empirical Study on Public Python Jupyter Notebooks" <https://arxiv.org/abs/2411.16795>
:   Analyzed crashes in Jupyter notebooks; found over 40% stem from API misuse and notebook-specific issues such as out-of-order execution.

Taipalus et al 2025: "Enhanced SQL error messages facilitate faster error fixing" <https://link.springer.com/article/10.1007/s10664-025-10695-1>
:   Enhanced SQL error messages helped developers fix queries faster than PostgreSQL's messages and increased their confidence in finding and recovering from errors.

Mohayeji et al 2025: "Securing dependencies: A comprehensive study of Dependabot's impact on vulnerability mitigation" <https://link.springer.com/article/10.1007/s10664-025-10638-w>
:   Dependabot security updates in JavaScript projects are usually merged within days and more often in projects with tests and CI, while manual fixes can take months.

da Matta Vegi & Valente 2025: "Understanding refactorings in Elixir functional language" <https://homepages.dcc.ufmg.br/~mtov/pub/emse2025-elixir-refactorings.pdf>
:   A catalog of 82 Elixir refactorings; 144 developers found 93% moderately relevant and 71% frequently used in production.

Eckmann et al 2025: "Use as Directed? A Comparison of Software Tools Intended to Check Rigor and Transparency of Published Work" <https://arxiv.org/abs/2507.17991>
:   A comparison of 11 automated rigor and transparency checking tools across nine criteria finds some criteria have a clear best tool while others need a combination.

Ghianni et al 2025: "Search-Based Fuzzing For RESTful APIs That Use MongoDB" <https://arxiv.org/abs/2507.20848>
:   Extending a tool to inspect MongoDB state during test generation and to insert data directly from test cases improved code coverage by 18% on six RESTful APIs.

Miller et al 2025: "'Maybe We Need Some More Examples:' Individual and Team Drivers of Developer GenAI Tool Use" <https://arxiv.org/abs/2507.21280>
:   Paired interviews with 54 developers on 27 teams attribute uneven GenAI adoption to how developers perceive the tool, engage with it, and persist when it fails; warns of a "Productivity Pressure Paradox" when organizations expect rapid gains without supporting learning. (I don't actually think that's much of a paradox.)

Hegewald & Beyer 2025: "Evaluating Software Supply Chain Security in Research Software" <https://arxiv.org/abs/2508.03856>
:   "This study analyses 3,248 high-quality, largely peer-reviewed research software repositories using the OpenSSF Scorecard. We find a generally weak security posture with an average score of 3.5/10. Important practices, such as signed releases and branch protection, are rarely implemented."

Dzialets et al 2025: "Everything You Need to Know About CS Education: Open Results from a Survey of More Than 18,000 Participants" <https://arxiv.org/abs/2508.05286>
:   The dataset is available at <https://zenodo.org/records/16754164>, which is awesome. As I've grumbled many times before, I really, *really* wish that a course on "data science for software engineering research" was part of every undergrad CS curriculum so that practitioners would understand and value work like this. If nothing else, that understanding would help people evaluate claims being made about AI and programmers' productivity.

Pan et al 2025: "The Hidden Cost of Readability: How Code Formatting Silently Consumes Your LLM Budget" <https://arxiv.org/abs/2508.13666>
:   Turns out that pretty formatting doesn't help LLMs, and removing it can significantly improve their efficiency.

Baltes et al 2025: "Evaluation Guidelines for Empirical Studies in Software Engineering involving LLMs" <https://arxiv.org/abs/2508.15503>
:   "We present…a taxonomy of LLM-based study types together with eight guidelines for designing and reporting empirical studies involving LLMs." This is important and useful work, and I hope the authors and others start scoring various reports and claims (both peer-reviewed and otherwise) using this checklist.

Larooij & Törnberg 2025: "Can We Fix Social Media? Testing Prosocial Interventions using Generative Social Simulation" <https://arxiv.org/abs/2508.03385>
:   The authors built a bots-only "social" network and found it inevitably spiraled down into partisan echo chambers, elite formation, and polarization. None of the six mitigation strategies they implemented (including chronological feeds, hiding likes, and bridging strategies) changed those outcomes.

Knutsen et al 2026: "Do-or-die software projects in Norway during the COVID-19 pandemic" <https://www.sciencedirect.com/science/article/pii/S0164121225002560>
:   The paper looks at Norwegian public institutions that had defied conventional wisdom about public sector inertia by successfully completing important, urgent, and unexpected development efforts, and identifies four common factors that led to success: (1) antecedent capabilities for collaboration, use of expertise, and interdisciplinary problem-solving; (2) characteristics of the project mandates including specificity of goals, importance, deadlines, and tie-in with societal mission; (3) emergent development practices that empowered a core team to make decisions, benefit from organizational support, and integrate effectively with diverse stakeholders; and (4) outcomes that reinforced the practices, such as success, pride in work, transparency, and continuous capability development.

Chattaraj et al 2025: "Who Wins the Race? (R Vs Python) - An Exploratory Study on Energy Consumption of Machine Learning Algorithms" <https://arxiv.org/abs/2508.17344>
:   Short version: there are very large differences between the two languages' efficiencies, but neither is consistently better than the other.

Cohen & Chugh 2025: "Code Style Sheets: CSS for Code" <https://lnkd.in/gGHXVdAx>
:   This is very cool and I hope it is widely adopted.

Brynjolfsson et al 2025: "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence" <https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf>
:   "Since the widespread adoption of generative AI, early-career workers in the most AI-exposed occupations have experienced a 13 percent relative decline in employment even after controlling for firm-level shocks [while] employment for workers in less exposed fields and more experienced workers has remained stable or continued to grow."

Grijseels et al 2025: "Ten simple rules for queer data collection and analysis by STEM researchers" <https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013091>
:   Offer researchers practical guidance on inclusive language, small populations, and study design when collecting and reporting data about queer people.

Christensen et al 2025: "ProbTest: Unit Testing for Probabilistic Programs" <https://arxiv.org/abs/2509.02012>
:   If you're incorporating LLMs into your tools, you're incorporating non-determinism; this paper presents the math behind one approach to testing that, and a PyTest plugin to go with it.

Shah et al 2025: "Tether: A Personalized Support Assistant for Software Engineers with ADHD" <https://arxiv.org/abs/2509.01946-aae5w>
:   The partner of a friend of mine is high-functioning autistic, and regards ChatGPT as a disability aid because it can get the tone of conversation right in a way that he has always struggled with. This brief paper looks at using such tools to support developers with ADHD; I don't know enough to evaluate it, but it's a really interesting use case.

Rau et al 2025: "Parse Tree Tracking Through Time for Programming Process Analysis at Scale" <https://arxiv.org/abs/2509.03668>
:   Tracks parse trees through students' keystroke logs at scale, revealing, among other things, that a third of commented-out code is eventually restored.

Anandayuvaraj et al 2025: "Learning From Software Failures: A Case Study at a National Space Research Center" <https://arxiv.org/abs/2509.06301>
:   "(1) Failure learning is informal, ad hoc, and inconsistently integrated into SDLC; (2) Recurring failures persist due to absence of structured processes; and (3) Key challenges, including time constraints, knowledge loss from turnover and fragmented documentation, and weak process enforcement, undermine systematic learning."

Cutrupi et al 2026: "Gender Diversity Interventions in Software Engineering: A Comprehensive Review of Existing Practices" <https://www.sciencedirect.com/science/article/pii/S1574013725000887?via%3Dihub>
:   Reveals a lack of interventions aimed at retaining women; few programs investing in employees' satisfaction with the work environment; a lack of outreach programs to create meaningful connections w/ companies and provide support in finding jobs; only one intervention incorporates long-term activities; very few build on a theoretical background.

Jewitt et al 2025: "From Hugging Face to GitHub: Tracing License Drift in the Open-Source AI Ecosystem" <https://arxiv.org/abs/2509.09873>
:   "We present the first end-to-end audit of licenses for datasets and models on Hugging Face, as well as their downstream integration into open-source software applications [which reveals] systemic non-compliance in which 35.5% of model-to-application transitions eliminate restrictive license clauses by relicensing under permissive terms."

Küüsvek & Anwar 2025: "Toward Greener Background Processes - Measuring Energy Cost of Autosave Feature" <https://arxiv.org/abs/2509.11738>
:   Includes "a case study of autosave implementations across three open-source Python-based text editors. Using 900 empirical software-based energy measurements, we identify key design factors affecting energy use, including save frequency, buffering strategy, and auxiliary logic such as change detection."

Patil 2025: "When Bugs Linger: A Study of Anomalous Resolution Time Outliers and Their Themes" <https://arxiv.org/abs/2509.16140>
:   …specific bug reports experience unusually long resolution times…with anomalies often clustering around test failures, enhancement requests, and user interface issues.

Wang et al 2025: "Incentives and Outcomes in Bug Bounties" <https://arxiv.org/abs/2509.16655>
:   Looks at the impact of Google increasing bug bounties in July 2024, and finds that it increased the volume of high-value bug received and "both redirected the attention of veteran researchers and attracted new top security researchers".

Diallo et al 2025: "Security Evaluation of Android apps in budget African Mobile Devices" <https://arxiv.org/abs/2509.18800>
:   Of 1544 applications, 145 disclose sensitive data, 249 expose critical components without sufficient safeguards, 226 execute privileged or dangerous commands, 79 interact with SMS messages, 33 perform silent installations, and one vendor-supplied package appears to transmit device IDs and locations to a third party.

Stray et al 2025: "Developer Productivity With and Without GitHub Copilot: A Longitudinal Mixed-Methods Case Study"
:   <https://arxiv.org/abs/2509.20353> Among other things, "…individuals who used Copilot were consistently more active than non-users, even prior to Copilot's introduction."

Kumar et al 2025: "Intuition to Evidence: Measuring AI's True Impact on Developer Productivity" <https://arxiv.org/abs/2509.19708>
:   "…demonstrates statistically significant productivity improvements, including an overall 31.8% reduction in PR review cycle time." Note: I tried to visit the authors' site 1mg.com to learn more about them, but was blocked at their end each time.

Liggesmeyer et al 2025: "Protocol Testing with I/O Grammars" <https://arxiv.org/abs/2509.20308>
:   Proposes a novel approach to protocol testing that combines input generation and output checking in a single framework.

Ouf et al 2025: "Reverse Engineering User Stories from Code using Large Language Models" <https://arxiv.org/abs/2509.19587>
:   "…a single illustrative example enables the smallest model (8B) to match the performance of a much larger 70B model. In contrast, structured reasoning via Chain-of-Thought offers only marginal gains, primarily for larger models."

Cutrupi et al 2025: "Women’s Participation in Student Software Development Teams: A Cross-Sectional Study on Role Distribution" <https://www.computer.org/csdl/journal/ts/5555/01/11175036/2adNMtMmb6M>
:   Looking at 85 student teams over seven years, finds that women are less likely than men to hold highly specialized technical roles, with little effect from team gender ratio or female leadership.

Kurniawan et al 2025: "Designing for Novice Debuggers: A Pilot Study on an AI-Assisted Debugging Tool" <https://arxiv.org/abs/2509.21067>
:   "…we aim to design an intuitive debugging assistant, CodeHinter, that combines traditional debugging tools with LLM-based techniques to help novice debuggers fix semantic errors while promoting active engagement in the debugging process. We present findings from our second design iteration…"

Hasan Amiri & Mainul Islam 2025: "Enhancing Python Programming Education with an AI-Powered Code Helper: Design, Implementation, and Impact" <https://arxiv.org/abs/2509.20518>
:   "The system demonstrated an 85% error resolution success rate, outperforming tools like pylint (62%) and GPT-4 (73%). Quantitative results revealed a 59.3% reduction in debugging time, with pre- and post-test assessments showing a 34% improvement in coding proficiency, particularly in recursion and exception handling"

Bifolco et al 2025: "CodeGenLink: A Tool to Find the Likely Origin and License of Automatically Generated Code" <https://arxiv.org/abs/2510.01077>
:   Proposes a GitHub CoPilot extension that suggests links containing code very similar to automatically generated code, and when possible, indicates the license of the likely origin of the code. The tool retrieves candidate links…then performs similarity analysis between the generated and retrieved code.

Schmid et al 2025: "Maven-Lockfile: High Integrity Rebuild of Past Java Releases" <https://arxiv.org/abs/2510.00730>
:   Their lockfiles capture all direct and transitive dependencies with their checksums, enabling high integrity builds, and is able to detect tampered artifacts.

Karakatsanis et al 2025: "PyTrim: A Practical Tool for Reducing Python Dependency Bloat" <https://arxiv.org/abs/2510.00674>
:   Their tool achieves 98.3% accuracy in replicating human-made changes; when run on 971 open-source packages, it identified and trimmed bloated dependencies in 39 of them.

Pan et al 2025: "Hamster: A Large-Scale Study and Characterization of Developer-Written Tests" <https://arxiv.org/abs/2509.26204>
:   Our results highlight that a vast majority of developer-written tests exhibit characteristics that are beyond the capabilities of current ATG (automatic test generation) tools.

Smite et al 2025: "A Wave of Resignations in the Aftermath of Remote Onboarding" <https://arxiv.org/abs/2510.05878>
:   HR data from 2016-2025 in Ericsson Sweden [showed that] employees onboarded remotely during the pandemic were significantly more likely to resign within their first three years, even after returning to the office.

Anderson et al 2025: "Who Do You Think You Are? Creating RSE Personas from GitHub Interactions" <https://arxiv.org/abs/2510.05390>
:   Characterizes research software engineers into Ephemeral Contributors, Occasional Contributors, Project Organisers, Moderate Contributors, Low-Process Closers, Low-Coding Closers, and Active Contributors based on GitHub data.

Rahman et al 2025: "Which Is Better For Reducing Outdated and Vulnerable Dependencies: Pinning or Floating?" <https://arxiv.org/abs/2510.08609>
:   Looked at npm, PyPI, and Cargo; floating minor version constraints are least likely to result in vulnerable dependencies, while floating major is least likely to become outdated.

Ganguly & Menzies 2025: "How Low Can You Go? The Data-Light SE Challenge" <https://arxiv.org/abs/2512.13524>
:   Across a hundred software engineering optimization tasks, simple methods using only a few dozen labels matched complex state-of-the-art optimizers, prompting a "data-light" research challenge.

Rocha et al 2025: "Challenges and Enablers: Remote Work for People with Disabilities in Software Development Teams" <https://arxiv.org/abs/2512.12965>
:   Surveys and interviews with disabled developers found that teammates and leaders underestimate the daily challenges of remote collaboration.

van Kempen et al 2025: "It's Not Easy Being Green: On the Energy Efficiency of Programming Languages" <https://arxiv.org/abs/2410.05460>
:   "Our analysis suggests that the choice of programming language implementation has no significant impact on energy consumption beyond execution time."

Kapitsaki et al 2025: "Analyzing developer discussions on EU and US privacy legislation compliance in GitHub repositories" <https://arxiv.org/abs/2512.10618>
:   By mining GitHub issues, the authors build a taxonomy of 24 categories of privacy-law compliance discussions, finding developers focus mostly on erasure, opt-out, access, consent, and cookies.

Saavedra et al 2025: "Environmental Impact of CI/CD Pipelines" <https://arxiv.org/abs/2510.26413>
:   It isn't good news…

Pinto 2026: "Do AI-Generated Tests Verify Anything?" <https://arxiv.org/abs/2612.22284>
:   Across eight agent-assisted industrial repositories, we measure twenty verification metrics and find that tests which look thorough often verify little: up to 30% of assertions check only that a value is present, files with full line coverage kill zero mutants, and one project's mutation score sits below its own threshold. Coverage therefore certifies execution, not verification, and a harness that trusts it will accept tests that prove nothing.

Ni et al 2026: "Independent Rebuilding of Rust Crates: An Empirical Study" <https://arxiv.org/abs/2612.21103>
:   Only 10.3% of releases are reproduced byte for byte; 68.6% of runs stop before comparison, mostly while locating the source code, determining the toolchain, or preparing the dependency index. Of the remaining 4,229 releases whose bytes differ, 1,717 differ only in archive properties, such as timestamps, or in the recorded commit identifier.

Yang et al 2026: "Are Good First Issues Still Good for OSS Newcomers in the GenAI Era?" <https://arxiv.org/abs/2612.19582
:   Short answer: AI has made things slightly worse.

Schwarz et al 2026: "Smaller Slices, Same Pie: Investigating Delivery Performance under a Four-Day Workweek" <https://arxiv.org/abs/2612.19423>
:   Sub-task throughput increased by 45% in the short term and 25% in the long term. However, these gains did not translate into higher story throughput. Instead, stories were divided into more sub-tasks, while median active time per sub-task decreased by 64%. Although flow efficiency appeared to recover in the long term, this improvement disappeared when applying a consistent definition of work status across study phases and reversed when comparing stable teams.

Grätz & Hähnle 2026: "Control Flow Trace Recording for Debugging, Testing, and Partial Verification" <https://arxiv.org/abs/2612.18879>
:   I'm a sucker for this kind of engineering…

Matsushita et al 2026: "Prototype Development and Initial Evaluation of an AST-Based Tool for Detecting the Year 2038 Problem" <https://arxiv.org/abs/2612.18319>
:   Yes, it's time to start worrying about this.

Nirmani et al 2026: "From Technical Fit to Contributor Fit: A Human Factor-Aware Approach to Open-Source Software Project Recommendation" <https://arxiv.org/abs/2612.17968>
:   "Overall, 47.82% of human factor-aware recommendations received high or very high relevance ratings, compared with 33.05% of technical factor-based recommendations. Similarly, 45.22% of human factor-aware recommendations received high or very high contribution likelihood ratings, compared to 25.22% of technical factor-based recommendations."

Mehta et al 2026: "Scaling Engineering Judgment at Roblox: Building Safe Autonomy into AI Code Review" <https://arxiv.org/abs/2612.17494>
:   I still don't know if "Engineers act on 73% of its findings, 91% of its clean sign-offs hold up, and it has autonomously landed more than 15,000 pull requests" is measuring the solution or our next problem."

Zhang et al 2026: "ReFlex: Verifying Real-World Distributed Systems in Rust through Refinement" <https://arxiv.org/abs/2612.17672>
:   If I had more years in front of me, I'd be doing a deep dive into formal verification of software right now, because damn, it's gotten exciting.

Alexandra Savelieva et al 2026: "UNAGI: An Operational Framework for Measuring Developer Performance in Agentic Coding" <https://arxiv.org/abs/2612.16094>
:   I particularly like how precisely they specify what they're measuring and how."

Remo H. Jansen et al 2026: "Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market" <https://arxiv.org/abs/2612.15607>
:   "Measured against the project's original Scrum plan, delivery was approximately twelve months ahead of schedule and at approximately 60% of the cost of the larger team it replaced. We frame these numbers honestly as single-case, uncontrolled observations and devote a section to threats to validity."

Reischl & Feurer 2026: "Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode" <https://arxiv.org/abs/2612.15434>
:   I don't know enough about the area to know whether their pitfall list is comprehensive, but it's good to see people thinking more carefully about this."

He et al 2026: "Diffo: Differential Auditing of Formalizations of Code" <https://arxiv.org/abs/2612.15219>
:   "We survey 279 public Lean repositories that formalize software and find that only 20 (7.2%) run the original and an executable model on shared inputs.

Queen & Zou 2026: "The Shelf Life of LLM Findings" <https://arxiv.org/abs/2612.14811>
:   "Of the 50 findings, 22 (44%) have expired, 17 (34%) have weakened, eight (16%) persist, and three (6%) have strengthened. All nine reasoning findings have expired or weakened…"

Frey & Schmitt 2026: "Orthogonal Scaling in Agentic AI: Why a 0.8B Small Language Model in the YPipe Full-Stack Neuro-Symbolic AI Platform Outperforms 70B-671B LLMs on Safety Guardrails" <https://arxiv.org/abs/2612.11826>
:   As Jon Udell and others have been saying, models in the cloud are the mainframes of AI; we're quickly moving to "models are just another kind of software you install and run on your own machine".

Molina et al 2026: "Leveraging API Documentation for Constraint-Aware Fuzzing" <https://arxiv.org/abs/2612.11345>
:   Uses LLMs to translate API documentation into constraints for a grammar-based fuzzing tool. It works pretty well, but I wonder what'll happen as more and more documentation is generated by and for LLMs.

Sobania & Briesch 2026: "Generate First, Fix Together: A Future for Open Source? Insights from Mining the Agentic Development of ArtCraft" <https://arxiv.org/abs/2612.07731>
:   Based on the ArtCraft project: "This suggests a new way to start open-source projects, in which agents generate the code first and the community fixes and extends it together." Personally, I think that once the novelty effect wears off, people are going to be much (much) less interested in contributing to machine-generated projects, but I've been wrong before…"

Eng & Hindle 2026: "A Large Scale Study to Understand Unreal Engine Blueprint Visual Scripting" <https://arxiv.org/abs/2612.06767>
:   A nice comparison of a visual coding environment with its textual alternative; I really wish we were seeing studies of this quality of agentic vs. non-agentic coding."

Croll 2026: "EuSpRIG at 25: From Cell Errors to Sociotechnical Risk in the Age of AI" <https://arxiv.org/abs/2612.07519>
:   A retrospective on a quarter century of studies of spreadsheets (which are still the world's most popular programming environment)."

Lyon et al 2026: "The Half-Life of a Syllabus: Software Change, Content Decay and Workload Allocation in Computing Education" <https://arxiv.org/abs/2612.06437>
:   "The fastest-changing courses, in data science, machine learning and deep learning, required a median of 1.4 to 1.5 hours of maintenance a year for every contact hour…maintenance alone can therefore absorb the entire preparation allowance, leaving no time to prepare the teaching itself."

Sun et al 2026: "ReproBoundary: How Reliably Can Coding Agents Reproduce AI Research Papers?" <https://arxiv.org/abs/2612.03381>
:   "Across 423 long-horizon runs spanning nine model-agent configurations and five base models, only 23.9% meet our execution success criteria, with execution emerging as the primary bottleneck and safety violations confirmed in 16.9% of assessable runs."

Chen et al 2026: "Green CI, Swallowed Errors: LLM Agents Clear Warnings but Keep the Bug" <https://arxiv.org/abs/2612.02421>
:   I'm starting to wonder if AI tools need the equivalent of LD50 measurements…"

Yeung 2026: "Managing Specification. Not code: A feasibility study of Graph -> Contract -> Code Deployment and Maintenance" <https://arxiv.org/abs/2612.01657>
:   If only because it uses D&D 5E combat rules as a test case."

Chen et al 2026: "HandsOffBench: Can Agents Autonomously Complete Everyday Projects from Start to Finish?" <https://arxiv.org/abs/2612.01122>
:   The short answer is "not really", but the big contribution is the benchmark itself."

Chopra 2026: "Not Worth the Effort: Generative AI and Effort Opacity in Collaborative Work" <https://arxiv.org/abs/2612.00544>
:   Another look at the psychology of review of AI artefacts and its impact.

Wessel et al 2026: "My Code Runs Fine, I Don't": Understanding How Software Professionals Work Through Chronic Pain" <https://arxiv.org/abs/2611.41594>
:   I wish I could send this paper back in time several decades…"

Ogenrwot et al 2026: "An Empirical Study on the Impact of String Interpolation on Program Readability and Comprehension" <https://arxiv.org/abs/2611.39048>
:   It's easy to say, "Oh, it's obvious that interpolation is better than concatenation," but (a) a lot of things that are obvious turn out to be wrong when examined closely, and (b) this is a great example of how we *should* have been evaluating features of programming languages for the last seventy years."

Monperrus 2026: "TinyMonOS: An Operating System Entirely Written by AI Built by a Compiler Entirely Written by AI" <https://arxiv.org/abs/2611.38658>
:   I'm going to have to read this one a second time before I comment on it…

Fortz et al 2026: "Trading Joules for Options: Exploring The Energy Price of Building Linux Kernel Configurations" <https://arxiv.org/abs/2611.37523>
:   "…build time is a good proxy to rank configurations by energy, while kernel size is less reliable.

Sun et al 2026: "From Code Changes to Slowdowns: An Empirical Study of Performance Regressions in Open-Source Database Kernels" <https://arxiv.org/abs/2611.36905>
:   I still wish I had built and offered an undergrad course on software performance…"

Smytzek & Zeller 2026: "How do Execution Features Improve Statistical Fault Localization? An Empirical Study" <https://arxiv.org/abs/2611.36733>
:   The answer is "not much", but that's valuable information - wish we saw more registered studies like this."

Jones-Wilson et al 2026: "Mars Sample Recovery Helicopter Aerial Mode Commander Design Using Executable Models" <https://arxiv.org/abs/2611.35189>
:   This is just cool."

Iannone et al 2026: "Human Reviewers' Attitudes Toward LLM-generated Security Patches: A Controlled Experiment" <https://arxiv.org/abs/2611.37680>
:   Because nothing in software engineering makes sense except in light of psychology.

Jiang et al 2026: "A Mixed-Methods Study of Personal Software Creation" <https://arxiv.org/abs/2611.31217>
:   On the one hand, I really like the idea of customization rather than configuration, and of people being able to (re-)shape tools to fit their own hands. On the other, in practice I think this means a million people (re-)writing the same functionality and not testing it properly."

Kaya et al 2026: "When an AI agent makes a mistake in a database, what decides the damage?" <https://arxiv.org/abs/2611.30483>
:   "Out of the box, the [database] engines differ less in what a mistake destroys than in what they let you undo.

Huq et al 2026: "Can Vibe Coding Produce Accessible Websites: An Empirical Study on LLM Coding Agents and Skills" <https://arxiv.org/abs/2611.29822>
:   "None of the 90 baseline websites was fully accessible, with an average of 80.43 violated interface elements. 13 WCAG SCs were violated at least once across the runs. Color contrast was the most prevalent issue, followed by labeling, semantic-structure, keyboard, and visualization failures."

Yang et al 2026: "AI Cannot Review What Humans Catch: A First Look at the Reviews of Agent Instruction Files" <https://arxiv.org/abs/2611.18582>
:   Small changes to agents.md and similar files can have major impact on projects, but "…over 70% of instruction-file changes receive no substantive review. When an AI reviewer substitutes for a human, it is structurally blind to the concerns that most need human judgment."

Torkamaan et al 2026: "Between Obligations and Evidence: A Participatory Study of Translating the EU AI Act into Technical Requirements" <https://arxiv.org/abs/2611.18439>
:   Looks at how 32 experts with different backgrounds translate regulatory obligations into technical requirements."

Yang et al 2026: "PrivacyPR: A Dataset of Real-World Privacy Fixes for Benchmarking Privacy-Aware Code Review" <https://arxiv.org/abs/2611.18293>
:   Early days, but glad to see people empirically measuring / quantifying these kinds of risks."

Reinking 2026: "Meta Build Systems as Logic Programs" <https://arxiv.org/abs/2611.17672>
:   Yes, "compile and link this software" is still an open problem…

Sousa & Correia 2026: "Patterns for Designing CI/CD Workflows" <https://arxiv.org/abs/2611.17276>
:   Exactly what the title says…"

Aman et al 2026: "Typify: A Tool for Usage-driven Type Inference in Python" <https://arxiv.org/abs/2611.14879>
:   "Evaluation on the ManyTypes4Py and Typilus datasets shows that Typify outperforms all static baselines and closely matches state-of-the-art hybrid deep learning approaches, while running approximately 10x faster."

Van Kenhove et al 2026: "Reducing Cold-Start Latency on the WebAssembly Edge via Locality and Network-Aware Scheduling" <https://arxiv.org/abs/2611.12620>
:   One of those things that I'm really grateful someone else is solving."

Dobrovolskii et al 2026: "Longtail-SWE: High-Quality SWE Tasks for Underrepresented Languages" <https://arxiv.org/abs/2611.10304>
:   "We introduce Longtail-SWE, a benchmark of 202 issue-resolution tasks across 13 languages with limited coverage in existing repository-level benchmarks: Clojure, Dart, Elixir, Erlang, F#, Haskell, Julia, Kotlin, Lua, OCaml, R, Scala, and Swift.

Gurov et al 2026: "Mismeasuring the Life of a Line of Code: Lessons Learned the Hard Way" <https://arxiv.org/abs/2611.10530>
:   "We studied 32.5 million line births in 120 TypeScript repositories and got several of these choices wrong at first. For ten of them, we compare the result as we first computed it, or as commonly done, with the result after correction. All ten change conclusions…"

Chen & Xia 2026: "NumericalDiff: Numerical Program Differencing via Value-Based Trace Alignment and Intervention" <https://arxiv.org/abs/2611.11213>
:   Niche, but interesting."

White et al 2026: "Feeling Easier, Working Harder: Cognitive Load in AI-Assisted Code Comprehension" <https://arxiv.org/abs/2611.12019>
:   "[Our] findings reveal that developers do not accurately perceive the cognitive resources they expend when managing AI tools.

Donaldson 2026: "From Formal Methods to Fuzzing and Back" <https://arxiv.org/abs/2611.12338>
:   "I reflect on whether generative AI might be the missing ingredient that allows formal methods to scale…"

Nagashima 2026: "Coding Agents in KVM: Practical Containment and User Control with Limited Resources" <https://arxiv.org/abs/2611.12823>
:   Hopefully by now there's no need to convince people that better sandboxing of AI agents is important.

Storey 2026: "Cognitive Tours: Making Understanding a Deliverable in AI-Assisted Development" <https://arxiv.org/abs/2611.08456>
:   A very thoughtful researcher building a tool to help understanding."

Rong et al 2026: "Fix One, Miss Another: Leveraging Historical Bug Fixes to Uncover Residual Bugs in Database Systems" <https://arxiv.org/abs/2611.07739>
:   "We evaluate [our tool] on MariaDB, MySQL, OceanBase, and CockroachDB [it] uncovers 61 previously unknown bugs, of which 57 have been confirmed by developers… These results demonstrate that historical bug fixes contain actionable semantic knowledge that can be systematically transferred across syntactic siblings to uncover otherwise overlooked defects.

Shakil et al 2026: "Code, Commits, and Complexity in the GenAI Era: A Longitudinal Study of Team-Based Capstone Projects" <https://arxiv.org/abs/2611.07297>
:   Undergrad capstone projects allow for an interesting like-vs-like comparision pre- and post-AI.

Zhao 2026: "Growing One's AI Tools: A Paradigm of Practice-Grown Tools" <https://arxiv.org/abs/2611.06132>
:   We're seeing an explosion of activity in end user programming; I'd love to see more research on it / support for it."

Nagashima 2026: "ProofStudio: Five Proof Assistants in the Browser" <https://arxiv.org/abs/2611.05540>
:   I gave up trying to learn Alloy, TLA+, Lean, and similar tools because the user experience was unpleasant; wrappers like this don't solve the problem, but hopefully will inspire others to humanize the process of program proof.

Sesari et al 2026: "Equal Access, Unequal Gains? GitHub Copilot and Productivity Among Developers with Disabilities" <https://arxiv.org/abs/2611.05056>
:   "These findings suggest that the wider availability of GitHub Copilot cannot be associated with a broad increase or decrease in observable development activity, while patterns of change varied across developers and disability groups." (Reminder: a neutral result is still a useful result.)"

Liu 2026: "Silent Instrument Errors Reorder Agent Leaderboards" <https://arxiv.org/abs/2611.04399>
:   "On a public agent leaderboard, a general-purpose agent trails a scaffold built for an airline customer-service benchmark by 13 points on the tasks that touch its database…The gap comes from the grader. The general agent often ends its conversations in a way that never triggers grading, so only about half of its episodes were scored and the rest were stored as failures."

Cuadron & Gupta 2026: "Built on Broken Assumptions (BOBA): Why Coding Agents Cannot Be Left Alone" <https://arxiv.org/abs/2611.02207>
:   "On average [agents] complete 95% of requests taken one at a time, but when requests are chained together they complete 51%…The cause is the mistakes agents miss. Coding agents declare a request done once their own tests pass even when those tests miss a mistake. The next request then builds on broken code and fails about twice as often. The mistake is rarely found later.

Patel et al 2026: "Do Coding Agents Catch Their Own Bugs? (They Don't.)" <https://arxiv.org/abs/2611.01181>
:   "We evaluate eleven large language models and find that FRR ranges from only 6.13% to 24.53%, indicating that models largely fail to address problems introduced by the first PR change.

Grossman & Hsu 2026: "Claude for Excel is Transformative for Basic Spreadsheet Modeling and Analysis" <https://arxiv.org/abs/2611.00163>
:   "Given very simple prompts, Claude generates extensive, accurate sensitivity and scenario analyses and reasonable plain English insights. Claude is Solver-aware and builds optimization models without specific prompting."

Kerr et al 2026: "Cognitive Inclusivity in AI Coding Assistants: Evidence from GitHub Copilot" <https://arxiv.org/abs/2610.41192>
:   "We identify five inclusivity issues concerning how Copilot explains suggestions, supports validation, facilitates learning, exposes its features, and influences the problem-solving process. Our findings suggest that common interaction paradigms in AI coding assistants can privilege certain cognitive styles while introducing additional cognitive effort for others."

Mahmud et al 2026: "When Modernization Breaks Working Code: A Single-File Study of LLMs on Legacy PHP" <https://arxiv.org/abs/2610.40269>
:   "Pasting a legacy file into an LLM and asking it to 'modernize this' is easy. But is the result better than leaving the code alone? Often, the answer is no. [W]e ask 5 LLMs to modernize 100 WordPress 4.0 PHP files to PHP 8.3 while preserving behavior, with no project context or execution feedback. Each model breaks 32-51 working files while repairing at most 10."

Xing et al 2026: "Mentorship, Interrupted: How GenAI Disrupts the GSoC Pipeline and Why Mentors Matter More" <https://arxiv.org/abs/2610.38167>
:   A study of GSoC mentorship finds GenAI makes contributors' proposals and answers weaker evidence of what they can do, shifting more checking onto mentors and prompting one organization to withdraw.

Tavantzis et al 2026: "Cognitive Debt in the GenAI Era - Listening to Practitioners' Voices on the Loss of Understanding" <https://arxiv.org/abs/2610.37888>
:   Finds cognitive debt accumulates unnoticed behind working code and passing tests, and advocates design rationale, review-sized changes, and comprehension gates to counter it.

Yang et al 2026: "Understanding Python Linters through a Comprehensive and Systematic Empirical Study" <https://arxiv.org/abs/2610.35485>
:   I know I'm a nerd, but I really enjoy this kind of compare-and-contrast study."

Baltes & Treude 2026: "Toward Evidence-Based Agentic Software Engineering" <https://arxiv.org/abs/2610.35348>
:   Looks at the current state of reporting in research on agentic software development (poor) and proposes something better."

Treude & Baltes 2026: "What Will Replace Pull Requests? Rethinking Software Collaboration for AI Agents" <https://arxiv.org/abs/2610.34933>
:   looks at what various software orgs are doing now to deal with the flood of slop, and proposes some interesting research ideas."

Barrak et al 2026: "Do AI Coding Agents Write Infrastructure as Code Like Humans? An Empirical Study of GitHub Pull Requests" <https://arxiv.org/abs/2610.34613>
:   short answer: "sort of but not really"

Starr et al 2026: "Theory of Developer Momentum: The Developer's Experience of Progress and the Craft of Maintaining Motion" <https://arxiv.org/abs/2610.24935>
:   Proposes a theory of developer momentum that distinguishes flow, momentum, and motivation, and applies it to agentic AI workflows.

Herbold 2026: "What Should a Software Team Spend on Agents? Simulation-Based Cost Optimization of Mixed AI-Human Teams" <https://arxiv.org/abs/2610.20394>
:   Simulating mixed human-agent team scenarios, the author finds escaped bugs dominate costs, agent capability matters more than token price, and even capable agents do not eliminate the need to spend more on developers. No idea if different simulation parameters would produce a different result.

Sas et al 2026: "The Code of Theseus: Can Agents Rebuild Software from Recovered Design Documents?" <https://arxiv.org/abs/2610.20068>
:   "We pose a software Ship of Theseus: a coding agent rebuilds 29 Commit0 libraries from the intent alone or with the recovered requirements and architecture, given only an interface contract and part of the tests. The artefacts do not significantly change the held-out pass rate but bring the rebuilt module structure significantly closer to the original.

Maquoi et al 2026: "Systematic Detection of Energy Regressions in Software Version Histories" <https://arxiv.org/abs/2610.19895>
:   This paper evaluates a tool for spotting energy consumption regressions across multiple commits to a software project.

Zhong & Rigger 2026: "Agentic Evolution of SQL Test Generators" <https://arxiv.org/abs/2610.14161>
:   "We evaluated Gungnir on SQLite, DuckDB, and PostgreSQL and found 44 bugs confirmed by developers, of which 34 have been fixed.

Pan et al 2026: "Do Modifications Made by Coding Agents Make Subsequent Software Maintenance Harder?" <https://arxiv.org/abs/2610.14768>
:   "These findings suggest that the main downstream cost of agent-written changes lies in inherited test failures rather than a measurable maintenance disadvantage in code that preserves earlier tested behavior."

Seddik 2026: "Skill Constellations: Tracing the Supply Chain of Agent Skills on GitHub" <https://arxiv.org/abs/2610.11169>
:   "A few repositories are the source of almost all copies, and GitHub stars do not identify them. Skill copies almost never change with their source, and a fix at the source therefore rarely reaches them.

Yeltekin & Bauer 2026: "Can LLMs Simulate Novice Programmers' Misconceptions?" <https://arxiv.org/abs/2610.10656>
:   "We evaluate 13 LLMs on generating, solving, simulating, and diagnosing novice programming misconceptions on code-tracing problems. Frontier models reliably perform these tasks, small models struggle with dynamic execution. Notably, code-tuned models fail…by reverting to correct execution. Misconception diagnosis is significantly easier in True/False formats than open-ended generation tasks."

Ma et al 2026: "Do Coding Agents Reuse Existing Code or Reinvent the Wheel?" <https://arxiv.org/abs/2609.35357>
:   "An audit over 3,000 turns shows that agents progressively stop exploring relevant repository code, reuse their own history less even when it is fully in the workspace, and leave duplicated logic in 50.8% of task chains by turn 5 - all while pass rates barely move.

Alizadeh et al 2026: "Green AI: Cost of LLM-Based Code Completion" <https://arxiv.org/abs/2609.33918>
:   "...smaller and heavily quantized models frequently achieve Pareto-optimal trade-offs, often providing accuracy comparable to larger FP16 models while consuming substantially less energy. Increasing model size or context length does not necessarily lead to proportionally better completion quality, while quantization can substantially improve energy efficiency with limited accuracy degradation."

Arman & Molybog 2026: "Compact Documentation for Coding Agents: A Benchmark, an Optimizer, and Why It Does Not Transfer" <https://arxiv.org/abs/2609.31587>
:   "We test the hypothesis that…better documentation helps an agent resolve real repository issues. Across two model families and ten repositories, and against a positive control confirming that our evaluation can detect a genuine improvement, we find that it does not.

Woirhaye 2026: "Joule-Profiler: Profiling the Energy Consumption of Build Automation Tools Made Easy" <https://arxiv.org/abs/2609.31228>
:   "Joule-Profiler is an open-source command-line tool for Linux that measures hardware energy consumption via Intel RAPL (CPU), NVML (NVIDIA GPU), and attributes it to user-defined program phases by monitoring standard output.

Takerngsaksiri et al 2026: "Who Finishes the Job? A Study of Follow-Up Fixes and Commit Authorship on AI Coding Agent Pull Requests" <https://arxiv.org/abs/2609.26847>
:   "These results show that agents currently largely finish their own job, but their merges still require fixing more often than human merges."

Shome et al 2026: "It Comes in Notebooks: Changes and Challenges when Operationalizing ML Prototypes" <https://arxiv.org/abs/2609.22903>
:   Interviews with a dozen ML practitioners identify 23 engineering changes and 20 quality attributes involved in moving notebooks to production, framing the work as repaying an "oversight debt" accumulated during prototyping.

Rahman et al 2026: "Why Do Pull Requests Go Silent? Uncovering the Barriers to Contribution Completion in Open-Source Code Review" <https://arxiv.org/abs/2609.22625>
:   Analyzes 14K stalled pull requests; finds silence stems from both communication breakdowns and technical blockers such as failing checks and environment mismatches, and that only 39.56% of contributors later submit another PR.

Rahman et al 2026: "Does Order Matter? An Empirical Investigation into the Impact of File Ordering on Code Review Effectiveness" <https://arxiv.org/abs/2609.22610>
:   (The answer is "yes, but only a little")

Green et al: "The Case for Automated Hyperspecialization: Evidence from SAT" <https://arxiv.org/abs/2609.14836>
:   "[We synthesized] hundreds of workload-specific SAT solvers at an average cost of $37 each. Our specialists outperform their competition-winning, general-purpose cousins by 5× on average, and by over 10× on a quarter of benchmark families."

Alami et al 2026: "The Psychological Costs of Artificial Intelligence Adoption in Software Engineering" <https://arxiv.org/abs/2609.03456>
:   "…software professionals experience accountability anxiety, craft identity disruption, meaning and satisfaction erosion, cognitive and workload intensification, and uncertainty distress. [They] manage these costs through practices that restore control, mitigate them through protective and identity-preserving adaptations, or absorb them, carrying what neither can resolve."

Pittala 2026: "The Import Tax: A Longitudinal Measurement of Startup Cost in the Python Ecosystem" <https://arxiv.org/abs/2609.02753>
:   Measuring 67K import sessions across the 500 most-downloaded PyPI packages, the author finds import costs are heavily skewed, grow about 4% a year, and are cut to 0.41x by Python 3.15's lazy imports, though 38 of 461 packages fail under them.

Magalhaes et al 2026: "Type Hints in Python Libraries and Frameworks: An Empirical Analysis of Adoption and Maintenance" <https://arxiv.org/abs/2609.02782>
:   Analyzed 1,000 popular Python repositories; 91% of libraries use type hints at least once but inconsistently, mainly as API contracts on parameters and return values rather than full implementation descriptions.

Xu et al 2026: "SWE-bench Science: Can Coding Agents Resolve Engineering Tasks in Science?" <https://arxiv.org/abs/2608.19799>
:   "Even the best-performing agent…achieves a pass@1 below 50%…We identify four recurring failure mechanisms: deficits in scientific knowledge or abstraction, misguided exploration or surface-level repair, incomplete repair coverage or system integration, and failures to generalize scientific knowledge beyond observed cases in our analysis."

Ledru et al 2026: "Rust Coreutils: Rebuilding Unix Foundations in a Modern Language" <https://arxiv.org/abs/2608.07135>
:   I don't think I'll ever learn Rust myself, but I'm glad to see work like this.

Geng et al 2026: "Mapping the Emerging Curriculum for AI-Assisted Software Engineering via Syllabus Analysis" <https://arxiv.org/abs/2608.05898>
:   interesting to see what people are trying… If anyone knows of a similar analysis for data science curricula, I'd be grateful for a pointer.

Peng et al 2026: "Can LLMs Test Terminal User Interfaces?" <https://arxiv.org/abs/2608.03743>
:   Some interesting findings, and their coverage tool and testing framework are open source for ratatui/Rust, bubbletea/Go, textual/Python, and ink/TypeScript.

Zięba-Kozarzewski 2026: "No Edges, No Verdict: A Large-Scale Empirical Study of Declared Dependency Graphs in 78K SBOMs in the Wild" <https://arxiv.org/abs/2607.22140>
:   "52.9% of SBOMs declare no edges at all, 8.8% declare a dependency block yet leave the majority of components isolated, and 38.3% form well-connected graphs.

Dietrich et al 2026: "No Snake Oil: Verifying Python Package Builds" <https://arxiv.org/abs/2607.21888>
:   "Although only 15.4% of macaron rebuilds and 19.1% of oss-rebuild rebuilds are byte-for-byte identical to the published PyPI wheels, daleq4py establishes wheel equivalence for 60.2% and 78.9% of source-equivalent rebuilds, respectively."

Gyevnár et al 2026: "Distributed Denial of Science: How Indirect Data Poisoning of AI Systems Can Industrialize Scientific Fraud" <https://arxiv.org/abs/2607.10712>
:   "…poisoning succeeds in 49.56% of runs, while the rate of poisoning detection is only 6.0%. The attack requires no topic-specific trigger-words, agent access, indirect prompt injection, or fabricated papers, only the open data ecosystem and misleading metadata"

Jewitt et al 2026: "Don't Trust the Label: License Laundering in AI Supply Chains" <https://arxiv.org/abs/2607.20300>
:   "62.3% of chains pass through at least one artifact with no declared license (concentrated in a small set of foundational datasets), and…every obligation-bearing license category falls below 7% end-to-end survival while the Permissive category reaches 95.1%."

Lu & Tian 2026: "Detecting Rendering Bugs in Imperative Data Visualization Libraries via Equivalent Mutations" <https://arxiv.org/abs/2607.12363>
:   "We evaluate VIZDETOUR on matplotlib, bokeh, and plotly using scripts collected from their official example galleries. VIZDETOUR discovers 47 previously unknown bugs, of which 39 are confirmed and 18 are fixed."

Leach-Krouse 2026: "Carnap Ten Years Later: Lessons Learned and Next Steps" <https://arxiv.org/abs/2607.07722>
:   I really, really wish more people would write retrospectives like this.

Cook et al 2026: "Verifying the Rust Standard Library" <https://arxiv.org/abs/2606.17374>
:   "We present what is, to the best of our knowledge, the largest verification campaign reported for a software library: an open, crowdsourced effort that integrates complementary verification tools into the continuous integration of a verification repository forked from the Rust standard library."

Wyrich et al 2026: "Software Engineering Podcasts: An Empirical Study of Their Potential as a Research Resource" <https://arxiv.org/abs/2605.26793>
:   (If I had it all to do over again, I'd have made https://neverworkintheory.org/ a podcast.)

Coelho et al 2026: "What Characterizes a Software Leader? Identifying Leadership Practices from Practitioners Social Media" <https://arxiv.org/abs/2605.00191>
:   "The findings indicate that software leadership is mainly associated with managerial and interpersonal practices rather than technical expertise."

Goyal et al 2026: "EnCoDe: Energy Estimation of Source Code At Design-Time" <https://arxiv.org/abs/2605.00504>
:   "Our results demonstrate stable, reproducible block-level estimations, with regressors achieving R^2 = 0.75 and classifiers achieving 80.6% accuracy in identifying energy hotspots, enabling developers to localize and address inefficient code regions early in the development process without execution."

Odrzywołek 2026: "All elementary functions from a single binary operator" <https://arxiv.org/abs/2603.21852>
:   A single 2-input gate suffices for all of Boolean logic in hardware. No comparable primitive has been known for continuous mathematics. I show that a single binary operator, eml(x,y)=exp(x)-ln(y), with the constant 1, generates constants such as e, pi, and i; operations including addition, subtraction, multiplication, division, and exponentiation and the usual transcendental and algebraic functions.

Tang et al 2026: "Programming by Chat: A Large-Scale Behavioral Analysis of 11,579 Real-World AI-Assisted IDE Sessions" <https://arxiv.org/abs/2604.00436>
:   "We analyze 74,998 developer messages from 11,579 chat sessions across 1,300 repositories and 899 developers using Cursor and GitHub Copilot. Our findings reveal three shifts in how programming work is organized: conversational programming operates as progressive specification, with developers iteratively refining outputs rather than specifying complete tasks upfront; developers redistribute cognitive work to AI, delegating diagnosis, comprehension, and validation rather than engaging with code and outputs directly; and developers actively manage the collaboration, externalizing plans into persistent artifacts, and negotiating AI autonomy through context injection and behavioral constraints."

Oliveira et al 2026: "Governance in Practice: How Open Source Projects Define and Document Roles" <https://arxiv.org/abs/2603.24879>
:   Finds identical role titles carry different responsibilities ("role drift") and a few maintainers accumulate technical, managerial, and community duties.

Schumm and Stiller 2026: "Functional Requirements for Decentralized and Self-Sovereign Identities" <https://arxiv.org/abs/2603.24250>
:   Derives a set of functional requirements for decentralized and self-sovereign identity systems to support reproducible evaluation and future development.

Enoiu et al 2026: "Folklore in Software Engineering: A Definition and Conceptual Foundations" <https://arxiv.org/abs/2601.21814>
:   Defines software engineering folklore and show how myths like the 10x developer and technical debt shape practice.

Sultana et al 2026: "The Role of Social Identity in Shaping Biases Against Minorities in Software Organizations" <https://arxiv.org/abs/2601.21259>
:   A vignette survey grounded in social identity theory finds career-development and task-selection bias are the most common forms of bias in software organizations, with women more than three times as likely as men to face them.

Tang et al 2026: "From Logic to Toolchains: An Empirical Study of Bugs in the TypeScript Ecosystem" <https://arxiv.org/abs/2601.21186>
:   "Our results reveal a fault landscape dominated not by logic or syntax errors but by tooling and configuration faults, API misuses, and asynchronous error-handling issues …while static typing in TypeScript has reduced traditional runtime and type errors, it has shifted fragility toward build systems and toolchains"

Ueyama & Shinagawa 2026: "Decoupling the Unix Dynamic Linker from the C Library" <https://arxiv.org/abs/2612.23815>
:   "This paper shows that the loader and libc can be separated. We define a small public interface between them. In it, the loader owns loading, linking and thread-local storage, and libc owns everything else. We reorganize glibc, musl and FreeBSD's libc around the interface without changing their ABIs and validate them with their own test suites."

Oukhay et al 2026: "Same Issues, Different Fixes: Code Quality in LLM-Generated and Human-Written Patches" <https://arxiv.org/abs/2612.23351>
:   "LLM-generated patches touch fewer files, affect a smaller portion of the codebase, and rely more heavily on adding code than on revising existing logic. They also introduce more cyclomatic complexity, while coupling and inheritance remain comparable across the two groups. LLM-generated patches include more documentation but more frequently introduce unused imports and overly broad exception handling."

Wu et al 2026: "SciProgramBench: Can Coding Agents Rebuild Scientific Software from Scratch?" <https://arxiv.org/abs/2612.26678>
:   "Even the strongest agents rebuild only part of a product," "Scientific software is harder to rebuild than the general-purpose programs," and (crucially for me), "Copied source code does not explain the scores."

Hu et al 2026: "Spot, Spell, Score: Rule-Aligned Fine-Grained Figure Skating Assessment" <https://arxiv.org/abs/2612.26562>
:   I did not know this was a thing.

Alfonso et al 2026: "The BESSER method: a Low-Code Workflow for Reliable Agentic Development" <https://arxiv.org/abs/2612.29338>
:   "We present a workflow for hybrid agentic low-code development that generates deterministically everything the application models can express, and delegates only the remainder to a coding agent."

Koval et al 2026: "Teaching Concurrent Algorithms with Lincheck and IntelliJ IDEA" <https://arxiv.org/abs/2612.30648>
:   "Our approach combines automated concurrency testing with interactive debugging features, including full execution trace, data structure state visualization, and time-travel debugging capabilities… Participants rated the recommendation of Lincheck for teaching at 4.90/5.0 and the four debugging features between 4.46 and 4.75/5.0."

Langr 2026: "Managing Per-Thread State in C++ Across Threading APIs and Implementations: An Experimental Study and Guidelines" <https://arxiv.org/abs/2612.30482>
:   This is basically what I did for a living for a couple of years in the mid-1990s; glad to see patterns written down, but sad that we're still using languages where those patterns are needed.

Suzuki et al 2026: "Porting a Production CFD Code from Fortran to C++ Using a Self-Hosted LLM with Bitwise Validation" <https://arxiv.org/abs/2612.30539>
:   The authors used a self-hosted model; after 18 days and 7.2G tokens (7.0G cached), they had bitwise validation of 110K lines of Fortran translated into C++. "However, stable operation of the self-hosted LLM and agent remained challenging…"

Panchenko & Piatygorskiy 2026: "Enrichment of the HEPscore Benchmark by Energy Consumption Assessment" <https://arxiv.org/abs/2612.30449>
:   Figuring out how much electricity your computer is actually using is a lot harder than you'd think.

Bell et al 2026: "Agentic Process Patterns: Teaching Students to Solve Timeless Challenges" <https://arxiv.org/abs/2612.29483>
:   Framed in terms of Alexander's gulf of execution vs. gulf of evaluation; I'm going to have to think about this one for a while…

Fornlund 2026: "Dunnock, an open-source nesting engine for sheet metal" <https://arxiv.org/abs/2612.29492>
:   Yes, people are still solving real-world problems with software.

Bae et al 2026: "ADTT: Identifying JavaScript Trackers via Interaction Simulation and Dynamic Taint Tracking" <https://arxiv.org/abs/2612.30492>
:   The arms race continues…

Guedes et al 2026: "Prompt, Guide, Verify: Preventing Security Defects Through Security-Aware Developer-AI Interaction" <https://arxiv.org/abs/2612.35367>
:   53 subjects did 5 security-sensitive programming tasks (a) without AI, (b) with unrestricted AI, and (c) with security-aware AI assistance. Group B created less secure code; group C did a lot better, not by reducing reliance on generated code, but by reshaping developers' activities.

Zarouei & Shokri 2026: "What Passing Tests Fail to Reveal About Automated C-to-Rust Translation" <https://arxiv.org/abs/2612.35176>
:   "Despite passing existing tests, automated translations retain existing defects and introduce 56 defect causes with runtime reports, including 16 memory safety violations."

Adejumo et al 2026: "The Code-Freeze Rush in Kubernetes" <https://arxiv.org/abs/2612.34971>
:   Looks at PRs submitted in the rush just before (fixed-date) Kubernetes releases. "PRs ready in the final week are more than twice as likely as earlier ones to have a problem found after release" but "four common explanations (kind of changes, pressure on review, crowded merge queue, the freeze itself) account for little of this gap"

Wang et al 2026: "Beyond Code Generation: Evaluating LLM Agents' Software Engineering Capabilities via Board Game Digitization" <https://arxiv.org/abs/2612.34655>
:   Neat idea: evaluate how good LLMs are at creating stateful software systems by seeing how well they handle the rules for boardgames.

Igarashi et al 2026: "It takes more than a good leader: What makes a software engineer great to lead?" <https://arxiv.org/abs/2612.39078>
:   I think followership skills are as important as leadership skills, so studies like this are very welcome.

Qin & Xie 2026: "Coding Agents Can Write Code. Can They Delete It?" <https://arxiv.org/abs/2612.39207>
:   "Overall, 56.8% of first-round patches removed every required target. Even among those that also passed the safety gate, 81.6% contained additional deletions that the scorer flagged as excess…Finding obsolete code and knowing when to stop are distinct skills."

Kafoe et al 2026: "'Making Our Life Less Monotonous' or 'Just Tick Things Off': An Exploratory Multi-Method Study of Toil" <https://dl.acm.org/doi/10.1145/3744916.3764540>
:   I hope the authors re-do this study in a couple of years as agents take on existing toil while creating more.

Bucaioni et al 2026: "Technical Credit: Industry Views on Benefits and Barriers" <https://dl.acm.org/doi/full/10.1145/3786583.3786862>
:   If we're going to talk about technical debt, we should talk about its opposite as well.

Bardsiri et al 2026: "On the GitHub Actions Language: Usage, Evolution, and Workflow Reliability" <https://arxiv.org/abs/2605.26825>
:   "We observe that only a small set of constructs and features are used very frequently, and that larger and more complex workflows are associated with higher failure rates and more maintenance effort. We identify specific features that are more likely to be linked with reliability and maintainability risks."

Sihler et al 2026: "Mostly Stable: On the Health and Evolution of the 28 Year Old R Ecosystem" <https://arxiv.org/abs/2612.45205>
:   Analyzes the evolution of all R packages on CRAN from 1998 to 2026; too many interesting findings to summarize easily here, so please do read the abstract or the whole paper.

Miranda-Pena et al 2026: "Impossible Requests: Eliciting Library Hallucinations in Python Code" <https://arxiv.org/abs/2612.47694>
:   The authors measure how often LLMs hallucinate on coding tasks by prompting them to do things that are impossible.

[nwit]: https://neverworkintheory.org/
[postmortem]: https://www.computer.org/csdl/magazine/so/5555/01/10424425/1Ulj1Qa8tJ6
