---
stepsCompleted: [1, 2, 3, 4, 5, 6]
status: complete
inputDocuments:
  - "PRD Summary (user-provided inline)"
  - "Stitch UI Screens (~100 screens in stitch-screens/)"
date: 2026-02-27
author: vitr
---

# Product Brief: VietBiz

## Executive Summary

VietBiz là nền tảng Local Guide và khám phá doanh nghiệp địa phương đầu tiên tại Việt Nam, khởi đầu tại TP.HCM. Với tagline **"Your local friend in every neighborhood"**, VietBiz kết nối người dùng với kiến thức bản địa authentic thông qua 2 trụ cột chính trong Phase 1: **tìm kiếm thông minh bằng ngôn ngữ tự nhiên** và **marketplace Local Guide** — nơi người bản xứ kiếm thu nhập từ kiến thức địa phương. Phase 2 sẽ mở rộng sang Local Services marketplace. Sản phẩm tận dụng thời điểm Việt Nam đang bùng nổ về ứng dụng công nghệ, đời sống nâng cao, và du lịch nội địa phát triển mạnh.

---

## Core Vision

### Problem Statement

Người dùng tại Việt Nam phải mất thời gian và chấp nhận rủi ro khi tìm kiếm dịch vụ/doanh nghiệp địa phương từ nhiều nguồn phân tán (Google Maps, Foody, Facebook groups, truyền miệng), đặc biệt khi ở khu vực không quen thuộc. Đồng thời, người bản địa sở hữu kiến thức địa phương quý giá nhưng không có kênh để monetize — và doanh nghiệp nhỏ thiếu công cụ quản lý danh tiếng trực tuyến.

### Problem Impact

- **Người tìm kiếm:** Tốn thời gian duyệt nhiều nguồn, rủi ro chọn sai, bỏ lỡ địa điểm hay chỉ người địa phương biết
- **Doanh nghiệp địa phương:** Mất cơ hội tiếp cận khách hàng, đặc biệt khách du lịch
- **Người có kiến thức bản địa:** Không có kênh kiếm thu nhập từ hiểu biết địa phương
- **Khách du lịch (nội địa & quốc tế):** Trải nghiệm thiếu authentic, phụ thuộc vào thông tin generic

### Why Existing Solutions Fall Short

| Giải pháp hiện tại | Hạn chế |
|---|---|
| Google Maps | Dữ liệu nông, thiếu human context, không có guide |
| Foody/ShopeeFood | Chỉ food delivery, không discovery hay guide |
| Facebook Groups | Không cấu trúc, khó tìm kiếm, không verify |
| Grab Services | Chỉ cleaning/massage cơ bản, không local expertise |

### Proposed Solution

VietBiz — nền tảng Local Guide + Business Discovery đầu tiên tại Việt Nam:

**Phase 1 (Launch - TP.HCM):**
1. **Smart Discovery:** Search NLP tiếng Việt, list view + map view, "Open Now" status, gọi trực tiếp, chỉ đường
2. **Local Guide Marketplace:** Guide profile với verified badge, booking flow (chọn ngày/giờ/điểm hẹn), thanh toán MoMo/VNPay, guide earnings dashboard
3. **Business Profile:** Gallery, reviews, thông tin chi tiết, giờ mở cửa
4. **Core Utilities:** Onboarding tiếng Việt, auth (Zalo/Phone OTP/Google), messaging

**Phase 2:**
5. **Local Services Marketplace:** RFQ 3 bước, service provider dashboard
6. **Deals & Khuyến mãi:** Business promotions, QR codes

**Phase 3:**
7. **Community & Gamification:** Leaderboards, badges, points
8. **Story Gallery:** Full-screen stories kiểu Instagram
9. **Price Comparison:** So sánh giá giữa các businesses

**Cold Start Strategy:** Team tự tạo content ban đầu để seed platform trước launch.

### Key Differentiators

1. **Human-first approach:** Local Guide xuất hiện ngay Home Screen — con người trước, directory sau
2. **Local Guide ecosystem:** Tính năng unique tạo flywheel — guide tạo content, content thu hút user, user tạo thu nhập cho guide
3. **NLP Search tiếng Việt:** Tìm kiếm tự nhiên tối ưu cho tiếng Việt ("ăn gì ngon ở đây")
4. **Authentic local knowledge:** Thông tin từ người bản xứ, không phải data generic
5. **Timing:** VN bùng nổ công nghệ + du lịch nội địa phát triển mạnh

---

## Target Users

### Primary Users

#### 1. Người Khám Phá (The Explorer) - Linh, 28 tuổi, nhân viên văn phòng

**Context:** Bất kỳ ai đang ở nơi không quen thuộc. **Launch target: khách du lịch nội địa** — high intent, viral loop tự nhiên qua Zalo/Facebook.

**Problem Experience:** Linh từ Hà Nội vào HCM du lịch cuối tuần. Mở Google Maps thấy hàng trăm kết quả nhưng không biết chỗ nào ngon thật. Hỏi Facebook group phải chờ reply. Chọn đại quán rating cao nhưng thất vọng vì toàn quán tourist trap.

**Motivation:** Tìm nhanh, tin được, khám phá những chỗ "chỉ dân địa phương mới biết"

**Success Moment:** Gõ "ăn gì ngon ở quận 4" → local guide gợi ý quán bún riêu đầu hẻm → trải nghiệm tuyệt vời → share Zalo cho bạn bè

**Magic Moment (UX):** Lần đầu được local guide gợi ý một chỗ mà Google Maps không hiện — và nó thật sự ngon. Đây là emotional peak quyết định retention.

#### 2. Người Dẫn Đường (The Local Guide) - Tuấn, 35 tuổi, chủ tiệm cà phê quận 1

**Context:** Bất kỳ người bản địa nào — chủ quán, sinh viên, food blogger, người về hưu — có kiến thức địa phương. Guide có thể đồng thời là business owner.

**Problem Experience:** Tuấn sống ở quận 1 hơn 10 năm, biết rõ từng con hẻm. Khách quen hay hỏi gợi ý nhưng anh không có cách biến kiến thức thành thu nhập thêm.

**Motivation:** Kiếm thêm thu nhập từ kiến thức bản địa, quảng bá khu vực mình sống/kinh doanh

**Success Moment:** Nhận request food tour quận 1 → dẫn tour 3 tiếng → kiếm 850.000đ → review 5 sao

**Trust & Transparency:** Nếu guide cũng là business owner, hiển thị badge "Chủ doanh nghiệp" + note *"Đây là doanh nghiệp của guide này"* khi gợi ý business của chính mình.

### Secondary Users

#### Business Owner (Phase 2) - Cô An, 45 tuổi, chủ quán phở gia truyền

**Context:** Chủ doanh nghiệp nhỏ. Phase 1: team VietBiz tạo profile. Phase 2: owner tự claim và quản lý listing.

**Problem Experience:** Quán phở ngon nổi tiếng trong khu nhưng chỉ khách quen biết. Không có công cụ quản lý online presence.

**Motivation:** Tiếp cận khách mới, đặc biệt khách du lịch. Quản lý danh tiếng online.

### User Journey

#### Searcher Journey (Khách du lịch nội địa)
1. **Discovery:** Bạn bè share link VietBiz trên Zalo, hoặc search app store trước chuyến đi
2. **Onboarding:** 3 bước → location → chọn HCM → option "Tôi đang du lịch tại HCM" để cá nhân hóa
3. **Core Usage:** Gõ "tôi muốn ăn phở ngon gần đây" → kết quả với gợi ý từ local guide → gọi/chỉ đường
4. **Magic Moment:** Local guide gợi ý chỗ mà Google Maps không hiện — và thật sự ngon
5. **Long-term:** Mỗi chuyến du lịch, mở VietBiz trước tiên. Save collections theo thành phố

#### Local Guide Journey
1. **Discovery:** Được team VietBiz mời, hoặc thấy quảng cáo "Kiếm tiền từ kiến thức địa phương"
2. **Onboarding:** Đăng ký → verify danh tính → tạo profile với expertise
3. **Core Usage:** Nhận request → chấp nhận → dẫn tour/gợi ý → thanh toán MoMo/VNPay
4. **Aha Moment:** Tháng đầu kiếm thêm 5-10 triệu từ 2-3 tiếng rảnh cuối tuần
5. **Long-term:** Build reputation → tăng giá → top guide khu vực

### Launch Strategy Insights
- **Target segment đầu tiên:** Khách du lịch nội địa (high intent, viral loop tự nhiên)
- **Seed content ưu tiên:** Các khu vực du lịch hot HCM — quận 1, quận 3, Thủ Đức
- **Fallback cho empty state:** Hiện team-generated content thay vì empty screen
- **Guide onboarding Phase 1:** Đơn giản hóa — cho phép gợi ý qua text trước, full booking flow sau

---

## Success Metrics

### User Success Metrics

**Searcher:**
- Tìm được kết quả phù hợp trong lần search đầu tiên (search-to-action rate > 40%)
- Thời gian từ search → gọi/chỉ đường < 60 giây
- Magic moment: nhận gợi ý từ local guide trong session đầu tiên

**Local Guide:**
- Nhận request đầu tiên trong 2 tuần sau đăng ký
- Thu nhập trung bình 3-5 triệu/tháng (part-time)
- Response rate > 80% cho incoming requests

### Business Objectives

**3 tháng (Launch):**
- 1.000 registered users
- 50 active guides
- Focus: TP.HCM — quận 1, 3, Thủ Đức
- Free model hoàn toàn

**12 tháng:**
- 20.000 users
- 200 active guides
- Mở rộng 2-3 thành phố (Hà Nội, Đà Nẵng)
- Bắt đầu explore monetization (Phase 2 features)

### Key Performance Indicators

| KPI | Target (3 tháng) | Target (12 tháng) |
|---|---|---|
| **MAU (Monthly Active Users)** | 500 | 10.000 |
| **D7 Retention** | 20% | 30% |
| **D30 Retention** | 10% | 15% |
| **Search-to-action rate** | 40% | 50% |
| **Guide fill rate** (requests accepted) | 60% | 80% |
| **Avg guide rating** | 4.5+ | 4.5+ |
| **Searches/session** | 2+ | 3+ |
| **Guide earnings/tháng (avg)** | 3M VND | 5M VND |

**North Star Metric:** **Weekly searches with guide interaction** — đo lường cả engagement lẫn giá trị core của platform (kết nối searcher với local knowledge).

**Vanity metrics tránh:** Số downloads, page views, số business listings (không phản ánh real value).

---

## MVP Scope

### Core Features (Must-have)

1. **NLP Search:** Tìm kiếm ngôn ngữ tự nhiên tiếng Việt ("ăn gì ngon gần đây"), kết quả list view + map view, filter cơ bản (khoảng cách, đánh giá, "Open Now")
2. **Business Profile cơ bản:** Tên, địa chỉ, giờ mở cửa, số điện thoại, ảnh gallery, gọi trực tiếp, chỉ đường
3. **Local Guide Profile + Gợi ý:** Guide đăng ký, verify, tạo profile với expertise. Khả năng gợi ý địa điểm cho searcher. Badge "Chủ doanh nghiệp" cho guide-owner.
4. **Onboarding + Auth:** 3 bước welcome, location permission, Phone OTP login
5. **Location-based Results:** GPS-based, hiển thị kết quả theo khoảng cách, ưu tiên khu vực du lịch HCM

### Out of Scope for MVP

| Feature | Lý do defer | Phase dự kiến |
|---|---|---|
| Guide booking flow (ngày/giờ/thanh toán) | Complex, cần validate demand trước | Phase 1.5 |
| Messaging/Chat | Gọi trực tiếp đủ cho MVP | Phase 1.5 |
| Reviews system | Team seed content trước, user review sau | Phase 1.5 |
| Guide earnings dashboard | Chưa có monetization Phase 1 | Phase 2 |
| Dark mode | UX polish, không ảnh hưởng core value | Phase 2 |
| Saved collections | Engagement feature, không critical | Phase 2 |
| Local Services/RFQ | Hoàn toàn khác vertical | Phase 2 |
| Deals & Khuyến mãi | Cần business owner tham gia | Phase 2 |
| Gamification/Leaderboards | Engagement layer | Phase 3 |
| Story Gallery | High effort, low priority | Phase 3 |
| Price Comparison | Cần data đủ lớn | Phase 3 |

### MVP Success Criteria

**Go/No-Go sau 3 tháng:**
- 1.000 registered users đạt được
- 50 active guides trên platform
- D7 retention >= 20%
- Search-to-action rate >= 40%
- Ít nhất 50% searchers có interaction với guide content

**Signals để scale:**
- Organic growth (users invite qua Zalo/Facebook không cần paid ads)
- Guides tự đăng ký mà không cần team recruit
- User feedback yêu cầu booking flow → validate demand cho Phase 1.5

### Future Vision

**Phase 1.5 (Tháng 4-6):** Guide booking + messaging + reviews — hoàn thiện core loop

**Phase 2 (Tháng 7-12):** Local Services marketplace, business owner self-claim, deals, earnings dashboard — mở monetization

**Phase 3 (Năm 2):** Gamification, story gallery, price comparison — engagement & retention layer

**Vision 2-3 năm:** VietBiz trở thành nền tảng local ecosystem #1 Việt Nam — mở rộng Hà Nội, Đà Nẵng, các thành phố du lịch. Từ discovery tool thành full local commerce platform: đặt tour, book dịch vụ, thanh toán, loyalty program. Potential B2B revenue từ business analytics và promoted listings.
