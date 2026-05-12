import random
import copy


# --- 1. CÁC HÀM PHỤ TRỢ (Dựa theo Pseudocode trên Slide) ---

def update_state(state, action, model):
    """
    Cập nhật trạng thái (vị trí số 0) và mô hình (bảng số)
    dựa trên hành động vừa thực hiện.
    """
    if action is None:
        return state, model

    r, c = state
    new_r, new_c = r, c

    # Tính toán tọa độ mới của ô '0'
    if action == 'U':
        new_r -= 1
    elif action == 'D':
        new_r += 1
    elif action == 'L':
        new_c -= 1
    elif action == 'R':
        new_c += 1

    # Cập nhật Model: Hoán đổi vị trí số 0 và số kề cạnh
    new_model = copy.deepcopy(model)
    new_model[r][c], new_model[new_r][new_c] = new_model[new_r][new_c], new_model[r][c]

    # Cập nhật State mới
    new_state = (new_r, new_c)

    return new_state, new_model


def rule_match(state):
    """
    Tìm các hành động hợp lệ (luật) từ trạng thái (tọa độ) hiện tại.
    """
    r, c = state
    possible_actions = []

    if r > 0: possible_actions.append('U')  # Có thể đi Lên
    if r < 2: possible_actions.append('D')  # Có thể đi Xuống
    if c > 0: possible_actions.append('L')  # Có thể sang Trái
    if c < 2: possible_actions.append('R')  # Có thể sang Phải

    return possible_actions


# --- 2. TÁC TỬ (AGENT) ---

def model_based_reflex_agent(persistent_memory):
    """
    Hàm thực thi chính của Agent.
    """
    # Lấy thông tin từ bộ nhớ
    state = persistent_memory['state']
    model = persistent_memory['model']
    action = persistent_memory['action']

    # BƯỚC 1: Cập nhật state (UPDATE-STATE)
    state, model = update_state(state, action, model)

    # BƯỚC 2: Tìm luật (RULE-MATCH)
    valid_rules = rule_match(state)

    # BƯỚC 3: Chọn action (action <- rule.ACTION)
    # Giống trên bảng, ta chọn Random(U, L) nếu có nhiều lựa chọn
    new_action = random.choice(valid_rules)

    # Lưu lại vào bộ nhớ persistent cho vòng lặp tiếp theo
    persistent_memory['state'] = state
    persistent_memory['model'] = model
    persistent_memory['action'] = new_action

    return new_action, persistent_memory


# --- 3. CHƯƠNG TRÌNH CHẠY THỬ (Giống bảng xanh) ---

# Khởi tạo mô hình bảng 3x3 như trên bảng
initial_model = [
    [1, 2, 3],
    [4, 5, 6],
    [8, 7, 0]
]
initial_state = (2, 2)  # Tọa độ của '0'

# Khởi tạo biến persistent
memory = {
    'state': initial_state,
    'model': initial_model,
    'action': None  # Lần đầu chưa có hành động trước đó
}

print("=== LẦN 1 ===")
print(f"State ban đầu = {memory['state']}")
print(f"Luật áp dụng = Random{rule_match(memory['state'])}")

# Cố định random seed để kết quả ra chữ 'U' giống hệt trên bảng (nếu bạn muốn thử random tự do thì xóa dòng này đi nhé)
random.seed(42)

action_1, memory = model_based_reflex_agent(memory)
print(f"Action được chọn = {action_1}")

print("\n=== LẦN 2 ===")
print(f"State hiện tại = {memory['state']}")
print("Mô hình bảng sau Lần 1:")
for row in memory['model']:
    print(row)

print(f"Luật áp dụng = Random{rule_match(memory['state'])}")
action_2, memory = model_based_reflex_agent(memory)
print(f"Action được chọn = {action_2}")