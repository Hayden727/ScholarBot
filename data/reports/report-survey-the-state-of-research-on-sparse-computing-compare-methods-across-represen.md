# Write report

## Scenario
Survey the state of research on Sparse Computing, compare methods across representative works, and identify under-explored directions.

## Plan

## Results
### **Abstract**

This synthesis paper examines the current landscape of sparse computation and machine learning, integrating findings from eight recent sources (2025-2026). The analysis reveals a paradigm characterized by co-evolution between specialized hardware architectures (e.g., Grace Hopper supercomputers, RISC-V chiplets) and increasingly sophisticated, sparsity-aware algorithms. Key methodological advancements are observed in sparse Bayesian inference, attention-based neural networks, and hybrid autoencoders, which collectively aim to enhance performance, robustness, and data efficiency. The evidence map categorizes developments into **Hardware for Sparse Computation**, **Machine Learning Algorithms for Sparse Data**, and **Applications & Implementation**. While significant progress is evident, critical risks persist, including hardware-software co-design complexity, over-reliance on synthetic data validation, and the "black-box" nature of advanced sparse models. Identified gaps include a lack of standardized sparse benchmarks, insufficient exploration of dynamic sparsity patterns, and the nascent state of real-time, adaptive sparse learning in industrial control systems. Future work must prioritize the creation of unified evaluation frameworks, deeper investigation into theoretical guarantees for sparse transformers, and the development of agile methodologies for deploying these advancements in mission-critical, data-scarce environments.

### **Evidence Map**

The synthesized evidence is organized into three primary categories:

1.  **Hardware for Sparse Computation:** This category encompasses innovations in computing architecture explicitly designed to accelerate sparse linear algebra and related operations.
    *   **Next-Generation Supercomputing:** The integration of NVIDIA Grace Hopper platforms into exascale systems like the Jupiter supercomputer promises transformative gains for sparse linear algebra workloads, leveraging unified memory and high-bandwidth interconnects [1].
    *   **Specialized Many-Core Processors:** Architectures like the 432-core Occamy system demonstrate a RISC-V-based, chiplet approach optimized for both dense and sparse computing, featuring high memory bandwidth (HBM2E) tailored for irregular data access patterns [5].
    *   **Implementation Frameworks:** Texts on sparse implementation provide the foundational principles and optimization techniques necessary to exploit these hardware advancements effectively [4].

2.  **Machine Learning Algorithms for Sparse Data:** This category focuses on novel algorithmic strategies designed to learn effectively from limited, incomplete, or inherently sparse datasets.
    *   **Bayesian & Probabilistic Methods:** Multitask sparse Bayesian learning frameworks are developed to handle small datasets, offering uncertainty quantification—a critical feature for domains like geoscience where data is scarce [2].
    *   **Attention & Hybrid Neural Architectures:** Novel models combine sparse attention mechanisms with extreme learning machines and ridge regression for robust learning [3], while transformer-based models are engineered to infer complex dynamics from sparse observational data [6]. Hybrid stacked sparse autoencoders are proposed for robust feature extraction across domains [8].
    *   **Real-Time Optimization:** ML-driven optimization frameworks are being adapted for real-time industrial control, though challenges remain in handling multivariate processes with sparse or streaming data [7].

3.  **Applications & Implementation:** This category bridges algorithmic and hardware advances to practical, domain-specific use cases and deployment considerations.
    *   **Scientific Computing:** Sparse linear algebra is a cornerstone for simulations in climate science, astrophysics, and engineering, directly targeted by hardware like Jupiter [1].
    *   **Geophysical & Physical Modeling:** Sparse Bayesian methods find application in modeling seismic attenuation and material properties with limited data [2], while transformers are applied to infer unknown dynamical systems [6].
    *   **Industrial Process Control:** The application of ML to optimize chemical processes represents a high-stakes domain where robustness and real-time adaptation are paramount [7].
    *   **Cross-Domain Feature Learning:** Hybrid autoencoders aim to create generalizable feature extractors for sparse data problems spanning multiple fields [8].

### **Results**

The review indicates a clear trend towards tighter integration of hardware and algorithmic design to address the challenges of sparsity. Hardware evolution is no longer solely about raw flops but about memory hierarchy and data movement optimized for non-zero elements, as seen in Grace Hopper's unified memory [1] and Occamy's HBM integration [5]. In parallel, the machine learning community is moving beyond simple regularization towards intrinsic sparsity exploitation through mechanisms like sparse attention [3] and Bayesian priors [2]. These methods do not merely tolerate sparse data but actively leverage sparsity for efficiency (e.g., reduced computational load) and generalization (e.g., preventing overfitting on small datasets). Successful applications in seismology [2] and dynamical systems inference [6] demonstrate the practical value of these approaches. However, the path from research prototype to robust, deployed system—particularly in real-time industrial environments [7]—remains complex and less documented.

### **研究现状 (Current State of Research)**

当前稀疏计算与机器学习的研究现状呈现出硬件与算法协同演进、面向特定领域纵深发展的鲜明特征。在硬件层面，研究重点已从通用计算峰值性能转向针对稀疏数据访问模式的特异性优化。以英伟达 Grace Hopper 超级芯片为代表的新型架构，通过 CPU 与 GPU 的紧密耦合及统一内存空间，旨在从根本上缓解稀疏线性代数运算中不规则数据访问导致的内存带宽瓶颈，为“木星”等百亿亿次级超级计算机处理大规模科学计算问题（如气候模拟、宇宙学仿真）提供了全新硬件基础 [1]。与此同时，开源指令集架构（RISC-V）催生了如 Occamy 这样的专用设计，其采用芯粒（Chiplet）技术和高带宽内存（HBM2E），在能效和吞吐量上为从 8 位到 64 位的稠密与稀疏计算提供了灵活高效的平台，标志着专用稀疏计算硬件向模块化、定制化方向发展 [5]。这些硬件进步为稀疏算法的实现提供了底层支撑，而相关的实现原理与优化技术研究则构成了连接硬件与上层应用的关键中间层 [4]。

在算法层面，研究核心聚焦于如何从有限、不完整或高维稀疏数据中有效学习。针对“小样本”问题，稀疏贝叶斯机器学习通过引入稀疏先验（如自动相关性确定，ARD）进行多任务学习，不仅能获得预测模型，还能提供宝贵的预测不确定性量化，这在地球物理参数反演等数据稀缺且解释性要求高的领域具有不可替代的价值 [2]。另一方面，深度学习社区正积极将“稀疏性”内化为模型的基本属性。例如，新型多立方体极限学习机整合了稀疏注意力机制与岭回归技术，旨在构建兼具鲁棒性与计算效率的模型 [3]；而基于 Transformer 的框架则被用于从稀疏观测中桥接已知与未知动力学，展示了其在复杂系统辨识中的潜力 [6]。此外，为了提升特征的鲁棒性与可迁移性，混合堆叠稀疏自编码器被提出，用于跨多个领域的稀疏数据进行稳健特征提取与分类 [8]。

在应用层面，研究呈现出从基础科学向工业控制扩散的趋势。稀疏线性代数是众多科学与工程仿真的核心，直接受益于上述硬件突破 [1]。在地球物理领域，基于稀疏贝叶斯的方法已成功应用于地震衰减和粘土参数建模 [2]。最具挑战性的前沿之一是工业过程控制，其中机器学习被用于多变量化学过程的实时优化，这对算法的实时性、鲁棒性和对稀疏流数据的适应能力提出了极高要求，相关研究正在探索但尚未成熟 [7]。总体而言，当前研究现状是一个由底层硬件驱动、中层算法创新、顶层应用需求共同塑造的活跃生态系统，但各层次间的融合与落地仍存在显著障碍。

### **方法对比 (Method Comparison)**

**硬件加速方法与算法创新方法的对比**
硬件与算法是解决稀疏计算挑战的两条互补路径，其理念、优势与局限截然不同。硬件方法（如 Grace Hopper [1]、Occamy [5]）的根本哲学是通过物理层面重新设计计算和存储架构来加速通用的稀疏运算原语（如 SpMV，稀疏矩阵向量乘法）。其优势在于性能增益具有普遍性：一旦硬件就位，上层的各类稀疏算法（从线性求解器到图神经网络）都能不同程度受益，无需修改算法本身。其性能上限高，能直接应对 Exascale 级别的计算需求。然而，局限性也非常明显：研发周期长、成本高昂、灵活性较低。特定的硬件优化可能随着算法范式的变迁而迅速过时。相比之下，算法创新方法（如稀疏贝叶斯 [2]、稀疏注意力 ELM [3]、稀疏 Transformer [6]）的哲学是通过数学和统计模型的设计，从根源上减少对计算和数据的依赖。其优势在于灵活性与适应性：这些算法可以通过软件更新快速迭代，能够针对特定问题结构（如时间序列的动力学、数据的特定先验分布）设计高度定制化的稀疏模式。例如，多任务稀疏贝叶斯能利用任务间的相关性，用极少的样本学习共享的特征表达 [2]。其局限性在于，算法层面的稀疏性优化最终仍需在现有硬件上执行，如果硬件对不规则计算的支持不佳，其理论上的效率优势可能无法完全发挥，甚至可能因控制流复杂而导致性能下降。因此，最有效的路径是硬件-软件协同设计（Co-Design），即像 Occamy 项目那样，算法需求指导硬件微架构设计，而硬件的特性（如片上网络、内存层级）也反过来影响算法实现策略 [4, 5]。

**稀疏贝叶斯学习与基于稀疏注意力的神经网络方法的对比**
同属算法范畴，稀疏贝叶斯学习与基于稀疏注意力的神经网络代表了处理稀疏数据的两种不同哲学流派。稀疏贝叶斯学习（如文献 [2] 所述）根植于概率图模型和贝叶斯推断框架。其核心是引入具有重尾分布的稀疏先验（如拉普拉斯先验、ARD 先验），通过贝叶斯后验推断自动实现特征选择或模型压缩，将大部分不相关的权重或特征的后验分布收缩至零附近。这种方法的核心优势在于其**可解释性与不确定性量化**。模型不仅能给出预测，还能提供预测方差（不确定性），这对于数据稀缺、决策代价高的领域（如地质勘探、医疗诊断）至关重要。此外，它对过拟合有天然的抵御能力，特别适合“小数据”场景。然而，其主要劣势在于**计算成本**。贝叶斯推断通常涉及高维积分或采样（如 MCMC），计算开销巨大，尽管稀疏先验能缓解一些问题，但对于超大规模参数模型（如现代深度网络）仍不适用。

相反，基于稀疏注意力的神经网络方法（如 [3, 6]）属于深度学习范式。其稀疏性并非通过概率先验产生，而是通过**结构化的计算图或动态掩码**来实现。例如，限定注意力只作用于输入序列中最重要的几个元素（局部注意力、轴向注意力等），或者通过学习到的门控机制来激活部分神经元。这种方法的核心优势在于**可扩展性和端到端学习能力**。它能与海量数据结合，通过梯度下降进行高效训练，并能够学习极其复杂的非线性映射，如在稀疏观测下推断整个动力系统 [6]。其劣势在于**黑箱特性**和**对数据量的依赖**。模型决策过程难以解释，不确定性估计需要额外模块（如 Monte Carlo Dropout），且在小数据集上容易表现不稳定或过拟合。文献 [3] 中结合岭回归便是一种旨在提升泛化能力的正则化尝试。简言之，稀疏贝叶斯是“谨慎的统计学家”，在数据不足时优先保证解释与可靠；而稀疏注意力网络是“强大的模式引擎”，在数据充足或问题复杂时追求极致的表达能力与性能。两者并非完全排斥，未来可能看到更多将贝叶斯不确定性融入深度稀疏架构的混合方法。

### **未充分研究方向 (Underexplored Research Directions)**

尽管当前研究取得了显著进展，但仍有多个关键方向尚未得到充分探索。首先，**动态与自适应稀疏模式的学习**是一个前沿盲点。现有研究中的“稀疏性”大多表现为静态的——要么由固定先验定义（如贝叶斯稀疏先验 [2]），要么由训练后得到的固定掩码决定（如修剪后的网络）。然而，在实际应用中，数据的重要特征或模型所需的激活模式可能是随着输入或上下文动态变化的。例如，在实时工业过程控制中，不同生产阶段的关键参数子集可能完全不同 [7]。能够根据当前输入实时、自适应地激活不同稀疏子网络的机制（即 Conditional Computation）研究尚处于初级阶段，缺乏高效且稳定的训练算法和理论分析。

其次，**面向稀疏计算的标准化基准测试与跨层优化工具链**严重缺失。硬件有 MLPerf 等基准，但针对稀疏计算，尤其是涵盖从底层硬件内核（Kernel）、编译器优化到上层稀疏算法端到端性能的标准化评估套件尚未建立。这使得不同硬件架构（如 Grace Hopper 与 Occamy [1, 5]）之间、不同稀疏算法（如贝叶斯方法与注意力方法 [2, 3]）之间的公平比较变得异常困难。研究者往往在自建的小规模数据集或仿真环境下验证，结论的普适性存疑。一个公开、全面、多层次的基准是推动领域健康发展的急需基础设施。

最后，**稀疏机器学习在安全关键与高可靠性系统中的验证与部署**研究不足。许多先进稀疏模型（特别是复杂的深度稀疏网络 [3, 6]）缺乏形式化的鲁棒性、安全性和可验证性保证。在自动驾驶、航空电子或金融风控等领域，模型的错误可能导致严重后果。当前研究多聚焦于提升精度和效率，但对稀疏模型在对抗性攻击下的脆弱性、在分布外（OOD）数据上的行为、以及其决策逻辑的形式化验证等方面关注甚少。如何将稀疏贝叶斯方法提供的**不确定性估计** [2] 与深度稀疏模型的**强大表达能力**结合，构建既高效又可靠（Safety-Critical）的智能系统，是一个极具价值但充满挑战的未充分探索方向。

### **Risks**

1.  **硬件-软件协同设计脱节的风险：** 专用稀疏计算硬件（如 [1, 5]）的快速发展可能超前于算法和软件生态的成熟度。这导致硬件潜力无法被充分释放，甚至出现“为稀疏而稀疏”的硬件设计，与实际主流稀疏算法（如Transformer的稀疏变体 [3, 6]）的数据访问模式不匹配，造成投资浪费和效率低下 [4]。
2.  **对合成数据与理想化假设的过度依赖风险：** 许多新颖的稀疏机器学习方法（如 [3, 6, 8]）在验证阶段严重依赖合成数据集或经过精心清洗的基准数据。这掩盖了真实世界稀疏数据的复杂性，如噪声非高斯、缺失模式非随机（MNAR）、以及动态演变等特性。在地球物理 [2] 和工业控制 [7] 等领域，这种差异可能导致模型部署后性能急剧下降。
3.  **可解释性与可验证性丧失的风险：** 追求极致的稀疏性和性能，可能导致模型成为更深的“黑箱”。例如，动态稀疏注意力机制 [6] 的决策逻辑比标准注意力更难追踪。在医疗、金融等需要合规与审计的领域，以及安全关键系统 [7] 中，这种复杂稀疏模型缺乏解释性工具和形式化验证方法，引入了可信度和责任认定的重大风险。

### **Gaps**

1.  **统一的、多层级稀疏计算基准测试框架缺口：** 目前缺乏一个被广泛接受的基准套件，能够同时评估从硬件稀疏计算单元（如Tensor Core对稀疏矩阵的支持）、编译器优化、到上层稀疏算法（线性代数库、稀疏机器学习模型）的端到端性能与能效。这阻碍了硬件（如 [1] vs [5]）和算法（如 [2] vs [3]）之间的公平对比与技术选型 [1, 4, 5]。
2.  **针对非静态与非随机稀疏模式的理论与算法缺口：** 现有稀疏性理论大多建立在数据缺失完全随机（MCAR）或由静态先验生成的假设上。然而，现实世界的稀疏性（如传感器失效、用户行为记录）往往是动态的、结构化的、或与数据值本身相关的（MNAR）。当前研究 [2, 6, 8] 对如何处理和利用这种复杂的、有信息的稀疏模式的理论基础和实践方法探索严重不足。
3.  **实时在线稀疏学习与自适应控制在复杂系统中的集成缺口：** 虽然工业过程控制被明确列为应用目标 [7]，但将先进的稀疏机器学习模型（尤其是需要迭代推断的贝叶斯方法 [2] 或计算量大的Transformer [6]）与严格的实时控制回路、多变量强耦合过程进行安全、稳定、高效的集成，仍是一个巨大的理论与实践鸿沟。现有研究多停留在离线优化或仿真阶段，缺乏在真实工业环境中的长期部署验证和应对突发工况的自适应学习机制。

### **Limitations**

本综述存在以下局限：首先，所依据的文献时间范围集中于2025-2026年，虽然能反映最新进展，但可能忽略了更早期的基础性工作所形成的完整技术演进脉络。其次，文献来源虽来自知名学术数据库，但主题范围相对集中于计算机科学与交叉应用工程领域，对数学、统计学界在稀疏性理论方面的最新进展可能覆盖不全。第三，由于部分文献（如会议论文 [1, 5]）侧重于前沿探索而非系统比较，其报告的性能提升或优势可能是在特定实验设置下取得的，其普适性有待更多独立研究验证。最后，本文的分析和结论基于公开文献的描述，未能接触到工业界可能未公开的专有技术（如在超大规模互联网公司的稀疏模型部署实践），因此对产业界最前沿状态的描绘可能存在盲区。

### **Future Work**

基于上述分析，未来研究应优先关注以下方向：
1.  **开发跨层稀疏计算基准与设计语言：** 亟需发起社区合作，建立涵盖微基准（稀疏内核）、组件基准（稀疏算子库）和应用基准（端到端稀疏机器学习任务）的标准化测试体系。同时，探索高层次稀疏计算描述语言或中间
### Key Terms Definition for Project Scope  

#### **Deep Research Agents**  
**Definition:** Advanced AI-driven systems or algorithms designed to autonomously conduct comprehensive, multi-layered investigations into specific domains. They synthesize data from diverse sources (e.g., academic literature, patents, industry reports), identify patterns, generate insights, and formulate evidence-based conclusions without continuous human intervention.  
**Scope Context:** In this project, "deep research agents" refer to tools or methodologies that will autonomously explore and analyze the battery materials ecosystem, including technological advancements, market trends, and sustainability challenges.  

#### **Battery Materials**  
**Definition:** The set of chemical compounds, elements, and engineered substances used to construct electrochemical energy storage devices, particularly rechargeable batteries. This includes but is not limited to:  
- **Cathode Materials** (e.g., lithium cobalt oxide, NMC—nickel manganese cobalt oxide).  
- **Anode Materials** (e.g., graphite, silicon composites).  
- **Electrolytes** (liquid, solid-state, or polymer-based).  
- **Separators & Additives.**  
**Scope Context:** The focus here is on materials critical to next-generation batteries (e.g., solid-state, sodium-ion, lithium-sulfur), emphasizing performance metrics (energy density, cycle life), supply chain dynamics, environmental impact, and innovation pathways.  

#### **Evidence Map**  
**Definition:** A systematic, visual representation of the existing knowledge base on a given topic, categorizing evidence by themes, gaps, quality, and relationships. It synthesizes fragmented information into an accessible format to guide decision-making, prioritization, or further research.  
**Scope Context:** For this project, an "evidence map" will organize and summarize research findings, patents, market analyses, and regulatory policies related to battery materials, highlighting consensus areas, contradictions, and underexplored opportunities.  

### **Interconnection in This Project**  
*Deep research agents* will be deployed to investigate *battery materials*, with their outputs structured into an *evidence map* to provide a clear, actionable overview of the field. This triad forms the methodological core of the research effort.
Collected 138 sources across expanded queries.
### **Abstract**

This synthesis paper examines the current landscape of sparse computation and machine learning, integrating findings from eight recent sources (2025-2026). The analysis reveals a paradigm characterized by co-evolution between specialized hardware architectures (e.g., Grace Hopper supercomputers, RISC-V chiplets) and increasingly sophisticated, sparsity-aware algorithms. Key methodological advancements are observed in sparse Bayesian inference, attention-based neural networks, and hybrid autoencoders, which collectively aim to enhance performance, robustness, and data efficiency. The evidence map categorizes developments into **Hardware for Sparse Computation**, **Machine Learning Algorithms for Sparse Data**, and **Applications & Implementation**. While significant progress is evident, critical risks persist, including hardware-software co-design complexity, over-reliance on synthetic data validation, and the "black-box" nature of advanced sparse models. Identified gaps include a lack of standardized sparse benchmarks, insufficient exploration of dynamic sparsity patterns, and the nascent state of real-time, adaptive sparse learning in industrial control systems. Future work must prioritize the creation of unified evaluation frameworks, deeper investigation into theoretical guarantees for sparse transformers, and the development of agile methodologies for deploying these advancements in mission-critical, data-scarce environments.

### **Evidence Map**

The synthesized evidence is organized into three primary categories:

1.  **Hardware for Sparse Computation:** This category encompasses innovations in computing architecture explicitly designed to accelerate sparse linear algebra and related operations.
    *   **Next-Generation Supercomputing:** The integration of NVIDIA Grace Hopper platforms into exascale systems like the Jupiter supercomputer promises transformative gains for sparse linear algebra workloads, leveraging unified memory and high-bandwidth interconnects [1].
    *   **Specialized Many-Core Processors:** Architectures like the 432-core Occamy system demonstrate a RISC-V-based, chiplet approach optimized for both dense and sparse computing, featuring high memory bandwidth (HBM2E) tailored for irregular data access patterns [5].
    *   **Implementation Frameworks:** Texts on sparse implementation provide the foundational principles and optimization techniques necessary to exploit these hardware advancements effectively [4].

2.  **Machine Learning Algorithms for Sparse Data:** This category focuses on novel algorithmic strategies designed to learn effectively from limited, incomplete, or inherently sparse datasets.
    *   **Bayesian & Probabilistic Methods:** Multitask sparse Bayesian learning frameworks are developed to handle small datasets, offering uncertainty quantification—a critical feature for domains like geoscience where data is scarce [2].
    *   **Attention & Hybrid Neural Architectures:** Novel models combine sparse attention mechanisms with extreme learning machines and ridge regression for robust learning [3], while transformer-based models are engineered to infer complex dynamics from sparse observational data [6]. Hybrid stacked sparse autoencoders are proposed for robust feature extraction across domains [8].
    *   **Real-Time Optimization:** ML-driven optimization frameworks are being adapted for real-time industrial control, though challenges remain in handling multivariate processes with sparse or streaming data [7].

3.  **Applications & Implementation:** This category bridges algorithmic and hardware advances to practical, domain-specific use cases and deployment considerations.
    *   **Scientific Computing:** Sparse linear algebra is a cornerstone for simulations in climate science, astrophysics, and engineering, directly targeted by hardware like Jupiter [1].
    *   **Geophysical & Physical Modeling:** Sparse Bayesian methods find application in modeling seismic attenuation and material properties with limited data [2], while transformers are applied to infer unknown dynamical systems [6].
    *   **Industrial Process Control:** The application of ML to optimize chemical processes represents a high-stakes domain where robustness and real-time adaptation are paramount [7].
    *   **Cross-Domain Feature Learning:** Hybrid autoencoders aim to create generalizable feature extractors for sparse data problems spanning multiple fields [8].

### **Results**

The review indicates a clear trend towards tighter integration of hardware and algorithmic design to address the challenges of sparsity. Hardware evolution is no longer solely about raw flops but about memory hierarchy and data movement optimized for non-zero elements, as seen in Grace Hopper's unified memory [1] and Occamy's HBM integration [5]. In parallel, the machine learning community is moving beyond simple regularization towards intrinsic sparsity exploitation through mechanisms like sparse attention [3] and Bayesian priors [2]. These methods do not merely tolerate sparse data but actively leverage sparsity for efficiency (e.g., reduced computational load) and generalization (e.g., preventing overfitting on small datasets). Successful applications in seismology [2] and dynamical systems inference [6] demonstrate the practical value of these approaches. However, the path from research prototype to robust, deployed system—particularly in real-time industrial environments [7]—remains complex and less documented.

### **研究现状 (Current State of Research)**

当前稀疏计算与机器学习的研究现状呈现出硬件与算法协同演进、面向特定领域纵深发展的鲜明特征。在硬件层面，研究重点已从通用计算峰值性能转向针对稀疏数据访问模式的特异性优化。以英伟达 Grace Hopper 超级芯片为代表的新型架构，通过 CPU 与 GPU 的紧密耦合及统一内存空间，旨在从根本上缓解稀疏线性代数运算中不规则数据访问导致的内存带宽瓶颈，为“木星”等百亿亿次级超级计算机处理大规模科学计算问题（如气候模拟、宇宙学仿真）提供了全新硬件基础 [1]。与此同时，开源指令集架构（RISC-V）催生了如 Occamy 这样的专用设计，其采用芯粒（Chiplet）技术和高带宽内存（HBM2E），在能效和吞吐量上为从 8 位到 64 位的稠密与稀疏计算提供了灵活高效的平台，标志着专用稀疏计算硬件向模块化、定制化方向发展 [5]。这些硬件进步为稀疏算法的实现提供了底层支撑，而相关的实现原理与优化技术研究则构成了连接硬件与上层应用的关键中间层 [4]。

在算法层面，研究核心聚焦于如何从有限、不完整或高维稀疏数据中有效学习。针对“小样本”问题，稀疏贝叶斯机器学习通过引入稀疏先验（如自动相关性确定，ARD）进行多任务学习，不仅能获得预测模型，还能提供宝贵的预测不确定性量化，这在地球物理参数反演等数据稀缺且解释性要求高的领域具有不可替代的价值 [2]。另一方面，深度学习社区正积极将“稀疏性”内化为模型的基本属性。例如，新型多立方体极限学习机整合了稀疏注意力机制与岭回归技术，旨在构建兼具鲁棒性与计算效率的模型 [3]；而基于 Transformer 的框架则被用于从稀疏观测中桥接已知与未知动力学，展示了其在复杂系统辨识中的潜力 [6]。此外，为了提升特征的鲁棒性与可迁移性，混合堆叠稀疏自编码器被提出，用于跨多个领域的稀疏数据进行稳健特征提取与分类 [8]。

在应用层面，研究呈现出从基础科学向工业控制扩散的趋势。稀疏线性代数是众多科学与工程仿真的核心，直接受益于上述硬件突破 [1]。在地球物理领域，基于稀疏贝叶斯的方法已成功应用于地震衰减和粘土参数建模 [2]。最具挑战性的前沿之一是工业过程控制，其中机器学习被用于多变量化学过程的实时优化，这对算法的实时性、鲁棒性和对稀疏流数据的适应能力提出了极高要求，相关研究正在探索但尚未成熟 [7]。总体而言，当前研究现状是一个由底层硬件驱动、中层算法创新、顶层应用需求共同塑造的活跃生态系统，但各层次间的融合与落地仍存在显著障碍。

### **方法对比 (Method Comparison)**

**硬件加速方法与算法创新方法的对比**
硬件与算法是解决稀疏计算挑战的两条互补路径，其理念、优势与局限截然不同。硬件方法（如 Grace Hopper [1]、Occamy [5]）的根本哲学是通过物理层面重新设计计算和存储架构来加速通用的稀疏运算原语（如 SpMV，稀疏矩阵向量乘法）。其优势在于性能增益具有普遍性：一旦硬件就位，上层的各类稀疏算法（从线性求解器到图神经网络）都能不同程度受益，无需修改算法本身。其性能上限高，能直接应对 Exascale 级别的计算需求。然而，局限性也非常明显：研发周期长、成本高昂、灵活性较低。特定的硬件优化可能随着算法范式的变迁而迅速过时。相比之下，算法创新方法（如稀疏贝叶斯 [2]、稀疏注意力 ELM [3]、稀疏 Transformer [6]）的哲学是通过数学和统计模型的设计，从根源上减少对计算和数据的依赖。其优势在于灵活性与适应性：这些算法可以通过软件更新快速迭代，能够针对特定问题结构（如时间序列的动力学、数据的特定先验分布）设计高度定制化的稀疏模式。例如，多任务稀疏贝叶斯能利用任务间的相关性，用极少的样本学习共享的特征表达 [2]。其局限性在于，算法层面的稀疏性优化最终仍需在现有硬件上执行，如果硬件对不规则计算的支持不佳，其理论上的效率优势可能无法完全发挥，甚至可能因控制流复杂而导致性能下降。因此，最有效的路径是硬件-软件协同设计（Co-Design），即像 Occamy 项目那样，算法需求指导硬件微架构设计，而硬件的特性（如片上网络、内存层级）也反过来影响算法实现策略 [4, 5]。

**稀疏贝叶斯学习与基于稀疏注意力的神经网络方法的对比**
同属算法范畴，稀疏贝叶斯学习与基于稀疏注意力的神经网络代表了处理稀疏数据的两种不同哲学流派。稀疏贝叶斯学习（如文献 [2] 所述）根植于概率图模型和贝叶斯推断框架。其核心是引入具有重尾分布的稀疏先验（如拉普拉斯先验、ARD 先验），通过贝叶斯后验推断自动实现特征选择或模型压缩，将大部分不相关的权重或特征的后验分布收缩至零附近。这种方法的核心优势在于其**可解释性与不确定性量化**。模型不仅能给出预测，还能提供预测方差（不确定性），这对于数据稀缺、决策代价高的领域（如地质勘探、医疗诊断）至关重要。此外，它对过拟合有天然的抵御能力，特别适合“小数据”场景。然而，其主要劣势在于**计算成本**。贝叶斯推断通常涉及高维积分或采样（如 MCMC），计算开销巨大，尽管稀疏先验能缓解一些问题，但对于超大规模参数模型（如现代深度网络）仍不适用。

相反，基于稀疏注意力的神经网络方法（如 [3, 6]）属于深度学习范式。其稀疏性并非通过概率先验产生，而是通过**结构化的计算图或动态掩码**来实现。例如，限定注意力只作用于输入序列中最重要的几个元素（局部注意力、轴向注意力等），或者通过学习到的门控机制来激活部分神经元。这种方法的核心优势在于**可扩展性和端到端学习能力**。它能与海量数据结合，通过梯度下降进行高效训练，并能够学习极其复杂的非线性映射，如在稀疏观测下推断整个动力系统 [6]。其劣势在于**黑箱特性**和**对数据量的依赖**。模型决策过程难以解释，不确定性估计需要额外模块（如 Monte Carlo Dropout），且在小数据集上容易表现不稳定或过拟合。文献 [3] 中结合岭回归便是一种旨在提升泛化能力的正则化尝试。简言之，稀疏贝叶斯是“谨慎的统计学家”，在数据不足时优先保证解释与可靠；而稀疏注意力网络是“强大的模式引擎”，在数据充足或问题复杂时追求极致的表达能力与性能。两者并非完全排斥，未来可能看到更多将贝叶斯不确定性融入深度稀疏架构的混合方法。

### **未充分研究方向 (Underexplored Research Directions)**

尽管当前研究取得了显著进展，但仍有多个关键方向尚未得到充分探索。首先，**动态与自适应稀疏模式的学习**是一个前沿盲点。现有研究中的“稀疏性”大多表现为静态的——要么由固定先验定义（如贝叶斯稀疏先验 [2]），要么由训练后得到的固定掩码决定（如修剪后的网络）。然而，在实际应用中，数据的重要特征或模型所需的激活模式可能是随着输入或上下文动态变化的。例如，在实时工业过程控制中，不同生产阶段的关键参数子集可能完全不同 [7]。能够根据当前输入实时、自适应地激活不同稀疏子网络的机制（即 Conditional Computation）研究尚处于初级阶段，缺乏高效且稳定的训练算法和理论分析。

其次，**面向稀疏计算的标准化基准测试与跨层优化工具链**严重缺失。硬件有 MLPerf 等基准，但针对稀疏计算，尤其是涵盖从底层硬件内核（Kernel）、编译器优化到上层稀疏算法端到端性能的标准化评估套件尚未建立。这使得不同硬件架构（如 Grace Hopper 与 Occamy [1, 5]）之间、不同稀疏算法（如贝叶斯方法与注意力方法 [2, 3]）之间的公平比较变得异常困难。研究者往往在自建的小规模数据集或仿真环境下验证，结论的普适性存疑。一个公开、全面、多层次的基准是推动领域健康发展的急需基础设施。

最后，**稀疏机器学习在安全关键与高可靠性系统中的验证与部署**研究不足。许多先进稀疏模型（特别是复杂的深度稀疏网络 [3, 6]）缺乏形式化的鲁棒性、安全性和可验证性保证。在自动驾驶、航空电子或金融风控等领域，模型的错误可能导致严重后果。当前研究多聚焦于提升精度和效率，但对稀疏模型在对抗性攻击下的脆弱性、在分布外（OOD）数据上的行为、以及其决策逻辑的形式化验证等方面关注甚少。如何将稀疏贝叶斯方法提供的**不确定性估计** [2] 与深度稀疏模型的**强大表达能力**结合，构建既高效又可靠（Safety-Critical）的智能系统，是一个极具价值但充满挑战的未充分探索方向。

### **Risks**

1.  **硬件-软件协同设计脱节的风险：** 专用稀疏计算硬件（如 [1, 5]）的快速发展可能超前于算法和软件生态的成熟度。这导致硬件潜力无法被充分释放，甚至出现“为稀疏而稀疏”的硬件设计，与实际主流稀疏算法（如Transformer的稀疏变体 [3, 6]）的数据访问模式不匹配，造成投资浪费和效率低下 [4]。
2.  **对合成数据与理想化假设的过度依赖风险：** 许多新颖的稀疏机器学习方法（如 [3, 6, 8]）在验证阶段严重依赖合成数据集或经过精心清洗的基准数据。这掩盖了真实世界稀疏数据的复杂性，如噪声非高斯、缺失模式非随机（MNAR）、以及动态演变等特性。在地球物理 [2] 和工业控制 [7] 等领域，这种差异可能导致模型部署后性能急剧下降。
3.  **可解释性与可验证性丧失的风险：** 追求极致的稀疏性和性能，可能导致模型成为更深的“黑箱”。例如，动态稀疏注意力机制 [6] 的决策逻辑比标准注意力更难追踪。在医疗、金融等需要合规与审计的领域，以及安全关键系统 [7] 中，这种复杂稀疏模型缺乏解释性工具和形式化验证方法，引入了可信度和责任认定的重大风险。

### **Gaps**

1.  **统一的、多层级稀疏计算基准测试框架缺口：** 目前缺乏一个被广泛接受的基准套件，能够同时评估从硬件稀疏计算单元（如Tensor Core对稀疏矩阵的支持）、编译器优化、到上层稀疏算法（线性代数库、稀疏机器学习模型）的端到端性能与能效。这阻碍了硬件（如 [1] vs [5]）和算法（如 [2] vs [3]）之间的公平对比与技术选型 [1, 4, 5]。
2.  **针对非静态与非随机稀疏模式的理论与算法缺口：** 现有稀疏性理论大多建立在数据缺失完全随机（MCAR）或由静态先验生成的假设上。然而，现实世界的稀疏性（如传感器失效、用户行为记录）往往是动态的、结构化的、或与数据值本身相关的（MNAR）。当前研究 [2, 6, 8] 对如何处理和利用这种复杂的、有信息的稀疏模式的理论基础和实践方法探索严重不足。
3.  **实时在线稀疏学习与自适应控制在复杂系统中的集成缺口：** 虽然工业过程控制被明确列为应用目标 [7]，但将先进的稀疏机器学习模型（尤其是需要迭代推断的贝叶斯方法 [2] 或计算量大的Transformer [6]）与严格的实时控制回路、多变量强耦合过程进行安全、稳定、高效的集成，仍是一个巨大的理论与实践鸿沟。现有研究多停留在离线优化或仿真阶段，缺乏在真实工业环境中的长期部署验证和应对突发工况的自适应学习机制。

### **Limitations**

本综述存在以下局限：首先，所依据的文献时间范围集中于2025-2026年，虽然能反映最新进展，但可能忽略了更早期的基础性工作所形成的完整技术演进脉络。其次，文献来源虽来自知名学术数据库，但主题范围相对集中于计算机科学与交叉应用工程领域，对数学、统计学界在稀疏性理论方面的最新进展可能覆盖不全。第三，由于部分文献（如会议论文 [1, 5]）侧重于前沿探索而非系统比较，其报告的性能提升或优势可能是在特定实验设置下取得的，其普适性有待更多独立研究验证。最后，本文的分析和结论基于公开文献的描述，未能接触到工业界可能未公开的专有技术（如在超大规模互联网公司的稀疏模型部署实践），因此对产业界最前沿状态的描绘可能存在盲区。

### **Future Work**

基于上述分析，未来研究应优先关注以下方向：
1.  **开发跨层稀疏计算基准与设计语言：** 亟需发起社区合作，建立涵盖微基准（稀疏内核）、组件基准（稀疏算子库）和应用基准（端到端稀疏机器学习任务）的标准化测试体系。同时，探索高层次稀疏计算描述语言或中间