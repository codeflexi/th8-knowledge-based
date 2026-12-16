---
title: AI Mastery Cheatsheet — แปดเรื่องที่ต้องอธิบายได้ ไม่ใช่แค่ท่องชื่อ
source: AI Mastery Cheatsheet — "The ML, deep learning and GenAI concepts every interview expects you to know" — ป้าย CrackML Academy ในภาพ — โพสต์ + ภาพที่ผู้ใช้แนบ
source_date: unknown
captured: 2026-12-15
type: infographic
tags: [#ai-learning, #machine-learning, #genai, #interview]
related: [[2026-12-09-python-ecosystem-ai-engineers]], [[2026-12-13-eval-engineering-101]], [[2026-12-15-agent-harness-twelve-terms]]
---

# AI Mastery Cheatsheet — แปดเรื่องที่ต้องอธิบายได้ ไม่ใช่แค่ท่องชื่อ

**Infographic:** [2026-12-15-ai-mastery-cheatsheet-infographic.html](../assets/2026-12-15-ai-mastery-cheatsheet-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-ai-mastery-cheatsheet-infographic.html)

**Replica TH8 theme:** [2026-12-15-ai-mastery-cheatsheet-th8.html](../assets/2026-12-15-ai-mastery-cheatsheet-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-ai-mastery-cheatsheet-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** คนที่ทำงาน AI ต้องรู้อะไรบ้าง และรู้แค่ไหนถึงจะเรียกว่าเข้าใจจริง

## เข้าใจใน 2 นาที
ทีม data ของบริษัทประกันแห่งหนึ่งสัมภาษณ์ผู้สมัคร AI engineer ผู้สมัครเล่าว่าทำโมเดลจับเคลมทุจริตได้ accuracy 98% กรรมการถามต่อว่า "เคลมทุจริตมีกี่เปอร์เซ็นต์ของทั้งหมด" ผู้สมัครตอบว่าราว 2% กรรมการเลยชี้ว่าโมเดลที่ตอบว่า "ไม่ทุจริต" ทุกใบก็ได้ 98% เหมือนกัน (ตัวอย่างสมมติ)

แก่นของภาพคือ AI เป็นแผนที่ที่ต่อกันเป็นวง ตรงกลางคือ AI Mastery แตกเป็นสี่ทิศ Machine Learning · Math & Data · Deep Learning · GenAI & LLMs แต่ละทิศมีกิ่งย่อย การรู้ชื่อกิ่งยังไม่พอ ต้องอธิบายได้ว่ากิ่งไหนต่อกับกิ่งไหน และใช้เมื่อไร เหมือนแผนที่เมือง ที่รู้ชื่อถนนทุกเส้นแต่ไปจากบ้านถึงที่ทำงานไม่ได้ก็ยังหลง

### 3 เรื่องที่ต้องจำ
1. **วัดผลให้ตรงงาน** — model evaluation คือการเลือกตัวชี้วัดที่ตรงกับความเสียหายจริง เช่น precision (ที่ทายว่าใช่ ใช่จริงกี่ส่วน) และ recall (ของจริงจับได้กี่ส่วน) · *ในฉากของเรา:* เคลมทุจริตหายาก ต้องดู recall กับ precision แทน accuracy
2. **พื้นฐานคณิตและข้อมูลอยู่ใต้ทุกอย่าง** — สถิติ การเตรียมข้อมูล และ data leakage (ข้อมูลอนาคตหลุดเข้ามาตอนสอน) ทำให้ผลดีเกินจริง · *ในฉากของเรา:* ถ้าใส่คอลัมน์ "ผลสอบสวน" ตอนสอน โมเดลจะดูเก่งแต่ใช้จริงไม่ได้
3. **GenAI ต่อยอดจากของเดิม** — RAG, agent, fine-tuning และ MLOps ยังต้องใช้การวัดผลและการเฝ้าดู drift (ข้อมูลจริงเปลี่ยนไปจากตอนสอน) · *ในฉากของเรา:* ผู้ช่วยตอบคำถามกรมธรรม์ต้องมี LLM eval และเฝ้าดูว่าคำถามลูกค้าเปลี่ยนไปไหม

**คำช่วยจำ:** วัดให้ตรง · ฐานต้องแน่น · ของใหม่ยืนบนของเก่า

### ระวัง
- ภาพเป็นรายการหัวข้อสำหรับสัมภาษณ์ ไม่ได้บอกลำดับการเรียน และไม่ได้บอกว่าตำแหน่งไหนต้องลึกแค่ไหน

### เล่าต่อใน 1 นาที
> มีคนบอกว่าโมเดลจับเคลมทุจริตแม่น 98% ฟังดูดีนะครับ แต่ถ้าเคลมทุจริตมีแค่ 2% โมเดลที่ไม่จับอะไรเลยก็ได้ 98% เหมือนกัน ภาพ AI Mastery Cheatsheet เลยเตือนว่า AI ไม่ได้มีแค่ prompt หรือ agent มันต่อกันเป็นวงตั้งแต่คณิต การเตรียมข้อมูล การวัดผล ไปจนถึง RAG และ MLOps คนที่เข้าใจจริงคือคนที่อธิบายได้ว่าแต่ละเรื่องต่อกันยังไง และรู้ว่าตอนไหนตัวเลขกำลังหลอกเรา

### ทำพรุ่งนี้
หัวหน้าทีม data หยิบโมเดลหนึ่งตัวที่ใช้อยู่ แล้วถามว่ารายงานตัวชี้วัดอะไร และตัวนั้นตรงกับความเสียหายจริงของธุรกิจไหม

---

## เจาะลึก
### โครงของต้นฉบับ
AI Mastery (กลาง) → Machine Learning (บน: Learning types · Model evaluation · Generalization) · Math & Data (ซ้าย: Math · Statistics · Data prep · Optimization) · Deep Learning (ขวา: Architectures · Training) · GenAI & LLMs (ล่าง: Tokens & embeddings · Prompting · RAG · Attention & context · Agents · Fine-tuning · MLOps & deploy) รายการย่อยดูที่ถ้อยคำจากต้นฉบับ

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| แปดเรื่องที่ควรรู้ก่อนสัมภาษณ์ | ใช้เป็น checklist ช่องว่างความรู้ของทีมได้ด้วย (ความเห็น) |
| ไม่ต้องจำทุกคำ ต้องอธิบายว่ามันต่อกันอย่างไร | ทดสอบความเข้าใจด้วยคำถาม "ถ้า… จะเกิดอะไร" แทนการถามนิยาม (ความเห็น) |
| RAG & Agents รวม MCP, memory, planning | ฝั่งองค์กรต้องเพิ่ม eval, guardrail และสิทธิ์ ซึ่งภาพไม่ได้ใส่ (อนุมาน) |

### มุมวิพากษ์
- เป็นแผนที่หัวข้อ ไม่มีระดับความลึกหรือเวลาที่ควรใช้
- ไม่มีเรื่องความปลอดภัย ความเป็นส่วนตัวของข้อมูล หรือ governance ซึ่งงานจริงในองค์กรต้องใช้
- ป้าย CrackML Academy บ่งว่าเป็นสื่อของสถาบันสอน ควรมองเป็นมุมของผู้สอน

### นำไปใช้
- **หัวหน้าทีม data** · ตัดสินว่าโมเดลไหนต้องรายงาน precision/recall แทน accuracy · วัดสัดส่วนโมเดลที่มีตัวชี้วัดตรงงาน (ต้องวัดก่อน)
- **HR + หัวหน้าทีม** · ตัดสินคำถามสัมภาษณ์แบบ "อธิบายการเชื่อมโยง" · วัดผลงานช่วงทดลองงานของคนที่ผ่าน (ต้องวัดก่อน)

### คนฟังอาจถาม
1. ผู้บริหารต้องรู้ทั้งแปดเรื่องไหม → ไม่ต้อง แต่ควรถามเรื่องการวัดผลและ drift ให้เป็น
2. เริ่มเรียนจากไหน → การวัดผลกับการเตรียมข้อมูลก่อน เพราะทุกกิ่งใช้ (ความเห็น)
3. RAG ต่างจาก fine-tuning อย่างไร → RAG หาข้อมูลมาให้ตอนตอบ fine-tuning ปรับตัวโมเดล

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Precision / Recall | สองตัวชี้วัดของการจำแนก | precision: ที่ทายว่าใช่ ใช่จริงกี่ส่วน · recall: ของจริงจับได้กี่ส่วน | เลือกตามต้นทุนของการพลาดแต่ละแบบ | จับเคลมทุจริต | ดูแค่ accuracy ตอนข้อมูลไม่สมดุล |
| Data leakage | ข้อมูลที่ตอนใช้จริงยังไม่มี หลุดเข้าไปตอนสอนโมเดล | โมเดลแอบเห็นคำตอบ | ผลทดสอบดีเกินจริง ใช้จริงพัง | ใส่ผลสอบสวนเคลม | ไม่ตรวจเวลาของแต่ละคอลัมน์ |
| Bias-variance tradeoff | สมดุลระหว่างโมเดลง่ายเกินกับจำเกิน | ง่ายไปก็พลาด จำเกินก็พลาดของใหม่ | เลือกความซับซ้อนให้พอดีกับข้อมูล | โมเดลลึกเกินกับข้อมูลน้อย | เพิ่มความซับซ้อนเพื่อไล่คะแนน |
| Drift monitoring | เฝ้าดูว่าข้อมูลจริงเปลี่ยนไปจากตอนสอน | โลกเปลี่ยน โมเดลไม่รู้ | ความแม่นลดเงียบ ๆ | พฤติกรรมเคลมหลังน้ำท่วม | deploy แล้วไม่ดูต่อ |
| LoRA | วิธี fine-tune โดยปรับพารามิเตอร์ส่วนเล็ก | เสริมชิ้นเล็กแทนสร้างใหม่ | ปรับโมเดลได้ถูกลง | ปรับให้เข้าใจศัพท์ประกัน | ใช้แทน RAG ทั้งที่ข้อมูลเปลี่ยนบ่อย |
**คำที่มีอยู่แล้ว:** [[glossary#MCP (Model Context Protocol)]] · RAG · Agent loop

## ทบทวนความจำ
1. สี่ทิศรอบ AI Mastery มีอะไร → Machine Learning · Math & Data · Deep Learning · GenAI & LLMs
2. ทำไม accuracy 98% อาจไม่มีความหมาย → ถ้าเคสที่สนใจมีแค่ 2% ตอบว่าไม่ทุกใบก็ได้ 98%
3. Data leakage คืออะไร → ข้อมูลที่ตอนใช้จริงยังไม่มี หลุดเข้ามาตอนสอน
4. MLOps & deploy ในภาพมีอะไร → model registry · LLM evals · drift monitoring
5. ข้อความปิดของโพสต์ → ไม่ต้องจำทุกคำ ต้องอธิบายได้ว่าต่อกันยังไง ใช้เมื่อไร และสำคัญอย่างไร

## เชื่อมโยง
- [[2026-12-09-python-ecosystem-ai-engineers]] — ภาพจากป้ายเดียวกัน ฝั่งเครื่องมือ Python
- [[2026-12-13-eval-engineering-101]] — LLM evals ในกิ่ง MLOps ขยายเป็นวิธีทำจริง
- [[2026-12-15-agent-harness-twelve-terms]] — กิ่ง Agents ขยายเป็นสิ่งที่ต้องสร้างรอบโมเดล

## ภาคผนวก
### โครงสร้างภาพ
พื้นน้ำเงินลายพิมพ์เขียว วงกลมกลาง "AI Mastery" ต่อเส้นไปสี่กล่องน้ำเงินเข้ม แต่ละกล่องแตกกิ่งเป็นกล่องสีอ่อนพร้อมรายการย่อย ป้าย CrackML Academy ใกล้กลาง
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| ภาพเป็นรายการแนวคิด ไม่มีตัวเลขหรือสถิติให้ตรวจ | ⚠️ ความเห็นของผู้ทำภาพ | ภาพต้นฉบับ |
### แหล่งอ้างอิง
- โพสต์และภาพที่ผู้ใช้แนบ (ไม่มีลิงก์)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: AI Mastery Cheatsheet · The ML, deep learning and GenAI concepts every interview expects you to know
- Machine Learning: Learning types (Supervised: Linear, logistic reg. · Decision trees, KNN · Random forest, XGBoost · SVM, Naive Bayes | Unsupervised: k-means, DBSCAN · Hierarchical clustering · PCA, SVD · t-SNE, UMAP) · Model evaluation (Classification: Precision, Recall · F1 score · ROC-AUC · Confusion matrix | Regression: MAE, RMSE · R² score · MAPE · Residual plots) · Generalization (Bias-variance · Regularization · Cross-validation)
- Math & Data: Math (Vectors & matrices · Eigenvalues, SVD · Derivatives, chain rule · Probability, Bayes' theorem) · Statistics (Distributions, CLT, hypothesis tests, p-values) · Data prep (Missing values · Scaling, encoding · Data leakage) · Optimization (Gradient descent · SGD, Adam · MSE, cross-entropy)
- Deep Learning: Architectures (CNN · RNN, LSTM · Transformer · Diffusion) · Training (Backprop · ReLU, softmax · Vanishing gradients · Dropout · Batch / LayerNorm · Early stopping)
- GenAI & LLMs: Tokens & embeddings · Attention & context · Prompting (Few-shot · Chain-of-thought) · RAG (Chunking · Vector search · Reranking) · Agents (Tool calling · MCP · Memory & planning) · Fine-tuning (LoRA, QLoRA · RLHF, DPO) · MLOps & deploy (Model registry · LLM evals · Drift monitoring)
- Badge: CrackML Academy

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Explain how it actually works` — แปล: คำถามที่แยกคนรู้จริง
2. `8 areas worth mastering` — แปล: แปดเรื่องที่ควรเชี่ยวชาญ
3. `explain how they connect, when to use them, and why they matter` — แปล: อธิบายการเชื่อมโยง เวลาใช้ และเหตุผล

**อ้างตรง:** "You don't need to memorize every concept."
**อ้างอิง:** CrackML Academy (ป้ายในภาพ) · AI Mastery Cheatsheet · LinkedIn (ไม่มีลิงก์) · ไม่ระบุวันที่
