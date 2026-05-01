# ERP 项目实施全流程自动化助手
# 基于 Claude Code 构建 | 金蝶 ERP 实施自动化工具
import os
from datetime import datetime

class ERPAutomationAssistant:
    def __init__(self, project_name):
        self.project_name = project_name
        self.output_dir = f"./output/{project_name}"
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_config_script(self, business_requirement):
        print(f"[1/3] 正在生成 {self.project_name} 配置脚本...")
        config = f"""-- 金蝶云星辰/云管家 标准配置脚本
-- 项目名称：{self.project_name}
-- 生成时间：{datetime.now()}
-- 业务需求：{business_requirement}

-- 1. 组织架构
INSERT INTO t_organization (name, code) VALUES ('{self.project_name}', 'ORG001');

-- 2. 基础档案
INSERT INTO t_supplier (name, status) VALUES ('默认供应商', 1);
INSERT INTO t_customer (name, status) VALUES ('默认客户', 1);
INSERT INTO t_material (name, type) VALUES ('成品', 'product');

-- 3. 业务流程
INSERT INTO t_process (name, type) VALUES ('采购流程', 'PURCHASE');
INSERT INTO t_process (name, type) VALUES ('销售流程', 'SALE');
INSERT INTO t_process (name, type) VALUES ('库存流程', 'STOCK');
"""
        with open(f"{self.output_dir}/config_script.sql", "w", encoding="utf-8") as f:
            f.write(config)
        print("✅ 配置脚本生成完成")

    def generate_test_cases(self):
        print(f"[2/3] 正在生成 {self.project_name} 测试用例...")
        content = f"""# {self.project_name} 测试用例
## 1. 采购流程测试
- 前置条件：供应商已录入
- 执行步骤：创建采购单 → 审核 → 入库
- 预期结果：单据状态正常，库存增加

## 2. 销售流程测试
- 前置条件：客户、物料已录入
- 执行步骤：创建销售单 → 审核 → 出库
- 预期结果：单据状态正常，库存减少
"""
        with open(f"{self.output_dir}/test_cases.md", "w", encoding="utf-8") as f:
            f.write(content)
        print("✅ 测试用例生成完成")

    def generate_implementation_doc(self):
        print(f"[3/3] 正在生成 {self.project_name} 实施手册...")
        doc = f"""# {self.project_name} 实施手册
## 一、项目概述
基于金蝶ERP实现进销存一体化管理。

## 二、实施步骤
1. 需求确认
2. 基础档案配置
3. 业务流程配置
4. 测试验证
5. 培训与上线

## 三、文件说明
- 配置脚本：config_script.sql
- 测试用例：test_cases.md
"""
        with open(f"{self.output_dir}/implementation_manual.md", "w", encoding="utf-8") as f:
            f.write(doc)
        print("✅ 实施手册生成完成")

    def run(self, requirement):
        print("=" * 50)
        print(f"🚀 开始执行项目：{self.project_name}")
        print("=" * 50)
        self.generate_config_script(requirement)
        self.generate_test_cases()
        self.generate_implementation_doc()
        print("\n🎉 全部完成！文件保存在：" + self.output_dir)

if __name__ == "__main__":
    assistant = ERPAutomationAssistant("小微企业ERP项目")
    assistant.run("实现采购、销售、库存一体化管理")