---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success]
classification:
  projectType: mobile_app + api_backend
  domain: general
  complexity: medium
  projectContext: greenfield
inputDocuments:
  - "product-brief-VietBiz-2026-02-27.md"
  - "Stitch UI Screens (~100 screens in stitch-screens/)"
workflowType: 'prd'
documentCounts:
  briefs: 1
  research: 0
  brainstorming: 0
  projectDocs: 0
---

# Product Requirements Document - VietBiz

**Author:** vitr
**Date:** 2026-02-27

## Executive Summary

VietBiz là nền tảng mobile Local Guide và Business Discovery đầu tiên tại Việt Nam, nhắm vào thị trường TP.HCM. Sản phẩm giải quyết vấn đề cốt lõi: người dùng — đặc biệt khách du lịch nội địa — phải mất thời gian và chấp nhận rủi ro khi tìm doanh nghiệp/dịch vụ địa phương từ nhiều nguồn phân tán (Google Maps, Foody, Facebook groups), trong khi người bản xứ sở hữu kiến thức địa phương quý giá nhưng không có kênh monetize.

Phase 1 tập trung 2 trụ cột: **(1) NLP Search** — tìm kiếm bằng ngôn ngữ tự nhiên tiếng Việt với kết quả location-based, và **(2) Local Guide Marketplace** — nơi người bản địa đăng ký làm guide, gợi ý địa điểm, và tạo thu nhập. Target: 1.000 users, 50 guides trong 3 tháng đầu. Free model hoàn toàn. Cold start strategy: team tự seed content.

Sản phẩm bao gồm cross-platform mobile app (Flutter/React Native) và backend API (REST/GraphQL) cho search, business data, guide marketplace, auth, và location services.

### What Makes This Special

**Human-first, directory-second.** Khác với mọi app hiện tại, VietBiz đặt con người (local guide) lên trước — user không chỉ xem listing mà được người bản xứ gợi ý chỗ "chỉ dân ở đây mới biết." Điều này tạo flywheel effect: guide tạo content → content thu hút user → user tạo thu nhập cho guide.

**Core insight:** Local guide không nhất thiết là tour guide chuyên nghiệp — mà là bất kỳ người bản địa nào (chủ quán, sinh viên, food blogger) có kiến thức về khu vực. Khi guide cũng là business owner, badge transparent "Chủ doanh nghiệp" duy trì trust.

**Timing:** Việt Nam đang trong giai đoạn bùng nổ ứng dụng công nghệ vào đời sống, đời sống nâng cao, và du lịch nội địa phát triển mạnh — tạo nhu cầu lớn cho local discovery platform đáng tin.

## Project Classification

| Attribute | Value |
|---|---|
| **Project Type** | Mobile App + API Backend |
| **Domain** | Local Business Directory / Marketplace |
| **Complexity** | Medium (two-sided marketplace, NLP, location services) |
| **Project Context** | Greenfield |
| **Target Platform** | Cross-platform (Flutter/React Native) + Backend API |
| **Launch Market** | TP.HCM, Việt Nam |

## Success Criteria

### User Success

**Searcher:**
- Tìm được kết quả phù hợp ngay lần search đầu tiên (search-to-action rate > 40%)
- Thời gian từ mở app → gọi/chỉ đường < 60 giây
- Magic moment trong session đầu: nhận gợi ý từ local guide mà Google Maps không có
- Cảm giác "đáng tin" — user chọn VietBiz thay vì hỏi Facebook group

**Local Guide:**
- Nhận request đầu tiên trong 2 tuần sau đăng ký
- Thấy profile views tăng đều hàng tuần
- Cảm giác "kiến thức của mình có giá trị" — được user cảm ơn/đánh giá tốt

### Business Success

| Metric | 3 tháng | 12 tháng |
|---|---|---|
| Registered users | 1.000 | 20.000 |
| Active guides | 50 | 200 |
| MAU | 500 | 10.000 |
| D7 Retention | 20% | 30% |
| D30 Retention | 10% | 15% |
| Cities | 1 (HCM) | 3 (HCM, HN, ĐN) |
| Revenue model | Free | Explore monetization |

**North Star Metric:** Weekly searches with guide interaction — đo cả engagement lẫn core value của platform.

### Technical Success

| Metric | Target |
|---|---|
| API response time (p95) | < 500ms |
| NLP search response time | < 2s |
| App cold start | < 3s |
| Uptime | 99.5% |
| Crash-free rate | > 99% |
| Search relevance accuracy | > 70% |

### Measurable Outcomes

**Go/No-Go sau 3 tháng:**
- 1.000 registered users đạt được
- 50 active guides trên platform
- D7 retention >= 20%
- Search-to-action rate >= 40%
- Ít nhất 50% searchers có interaction với guide content
- Organic growth signal: users invite qua Zalo/Facebook

## Product Scope

### MVP - Minimum Viable Product

1. **NLP Search:** Tìm kiếm ngôn ngữ tự nhiên tiếng Việt, list view + map view, filter (khoảng cách, đánh giá, "Open Now")
2. **Business Profile cơ bản:** Tên, địa chỉ, giờ mở cửa, SĐT, ảnh, gọi trực tiếp, chỉ đường
3. **Local Guide Profile + Gợi ý:** Đăng ký, verify, profile với expertise, gợi ý địa điểm, badge "Chủ doanh nghiệp"
4. **Onboarding + Auth:** 3 bước welcome, location permission, Phone OTP
5. **Location-based Results:** GPS, kết quả theo khoảng cách, ưu tiên khu vực du lịch HCM

### Growth Features (Post-MVP)

**Phase 1.5 (Tháng 4-6):**
- Guide booking flow (ngày/giờ/điểm hẹn/thanh toán MoMo/VNPay)
- Messaging/Chat giữa user và guide/business
- Reviews system (rating, tags, photos)

**Phase 2 (Tháng 7-12):**
- Local Services Marketplace (RFQ 3 bước)
- Business owner self-claim profile
- Deals & Khuyến mãi (QR codes)
- Guide earnings dashboard
- Dark mode
- Saved collections

### Vision (Future)

**Phase 3 (Năm 2):**
- Community & Gamification (leaderboards, badges, points)
- Story Gallery (full-screen stories)
- Price Comparison
- Mở rộng Hà Nội, Đà Nẵng
- B2B revenue: business analytics, promoted listings
- Full local commerce platform: đặt tour, book dịch vụ, loyalty program
