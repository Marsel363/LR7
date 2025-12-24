class AdjacencyList:
    def __init__(self):
        self.tree = {
            "Каталог": ['Электроника', 'Дом', 'Одежда и обувь'],
            "Электроника": ['Наушники', 'Смартфоны', 'Компьютерная техника'],
            "Наушники": [],
            "Смартфоны": [],
            "Компьютерная техника": [],
            "Дом": ['Интерьер', 'Хоз товары'],
            "Интерьер": ['Свечи', 'Картины'],
            "Свечи": [],
            "Картины": [],
            "Хоз товары": ['Для уборки', 'Для ухода за обувью', 'Инвентарь'],
            "Для уборки": [],
            "Для ухода за обувью": [],
            "Инвентарь": [],
            "Одежда и обувь": ["Мужская одежда", "Женская одежда"],
            "Мужская одежда": [],
            "Женская одежда": [],
        }

    def print_tree(self, node=None, level=0):
        if node is None:
            node = 'Каталог'
        print(" " * level + node)
        for child in self.tree.get(node, []):
            self.print_tree(child, level + 1)


class NestedSet:
    def __init__(self):
        self.tree = [
            ("Каталог", 1, 32),
            ("Электроника", 2, 9),
            ("Наушники", 3, 4),
            ("Смартфоны", 5, 6),
            ("Компьютерная техника", 7, 8),
            ("Дом", 10, 25),
            ("Интерьер", 11, 16),
            ("Свечи", 12, 13),
            ("Картины", 14, 15),
            ("Хоз товары", 17, 24),
            ("Для уборки", 18, 19),
            ("Для ухода за обувью", 20, 21),
            ("Инвентарь", 22, 23),
            ("Одежда и обувь", 26, 31),
            ("Мужская одежда", 27, 28),
            ("Женская одежда", 29, 30),
        ]

    def print_tree(self):
        sorted_tree = sorted(self.tree, key=lambda x: x[1])
        stack = []

        for node_id, left, right in sorted_tree:
            while stack and left > stack[-1][2]:
                stack.pop()

            level = len(stack)
            print(" " * level + node_id)
            stack.append((node_id, left, right))


class AdjacencyListToNestedSetConverter:
    def __init__(self, adjacency_list):
        self.adjacency_list = adjacency_list
        self.nested_set = NestedSet()
        self.counter = 1
        self.result = []

    def convert(self):
        self._traverse('Каталог')
        self.nested_set.tree = self.result
        return self.nested_set

    def _traverse(self, node_id):
        left = self.counter
        self.counter += 1

        for child in self.adjacency_list.tree.get(node_id, []):
            self._traverse(child)

        right = self.counter
        self.counter += 1
        self.result.append((node_id, left, right))


class NestedSetToAdjacencyListConverter:
    def __init__(self, nested_set):
        self.nested_set = nested_set
        self.adjacency_list = AdjacencyList()

    def convert(self):
        self.adjacency_list.tree = {}

        sorted_nodes = sorted(self.nested_set.tree, key=lambda x: x[1])
        stack = []

        for node_id, left, right in sorted_nodes:
            while stack and left > stack[-1][2]:
                stack.pop()

            if not stack:
                self.adjacency_list.tree[node_id] = []
            else:
                parent_id = stack[-1][0]
                if parent_id not in self.adjacency_list.tree:
                    self.adjacency_list.tree[parent_id] = []
                self.adjacency_list.tree[parent_id].append(node_id)
                self.adjacency_list.tree[node_id] = []

            stack.append((node_id, left, right))

        return self.adjacency_list