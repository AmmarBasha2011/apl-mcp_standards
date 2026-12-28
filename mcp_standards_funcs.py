"""مولّد تلقائياً — مكتبة mcp_standards لـ APL.

مكتبة mcp_standards للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_standards، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_STANDARDS_FUNCS = {
    "مكتبة_اوتولوج_اوتو_لوجير": "mcp_standards.autolog.AutoLogger",
    "مكتبة_اوتولوج_اوتو_لوجير_سجل_تول_يكسيكوتيون": "mcp_standards.autolog.AutoLogger.log_tool_execution",
    "مكتبة_اوتولوج_اوتو_لوجير_شاولد_سجل": "mcp_standards.autolog.AutoLogger.should_log",
    "مكتبة_اوتولوج_اوتولوج_تول": "mcp_standards.autolog.autolog_tool",
    "مكتبة_اوتولوج_جلب_اوتولوجير": "mcp_standards.autolog.get_autologger",
    "مكتبة_ستانداردس_إعداد_بارسير_إعداد_بارسير": "mcp_standards.standards.config_parser.ConfigParser",
    "مكتبة_ستانداردس_إعداد_بارسير_إعداد_بارسير_بارس_باكاج_جسون": "mcp_standards.standards.config_parser.ConfigParser.parse_package_json",
    "مكتبة_ستانداردس_إعداد_بارسير_إعداد_بارسير_بارس_بريتير": "mcp_standards.standards.config_parser.ConfigParser.parse_prettier",
    "مكتبة_ستانداردس_إعداد_بارسير_إعداد_بارسير_بارس_بيثون_إعداد": "mcp_standards.standards.config_parser.ConfigParser.parse_python_config",
    "مكتبة_ستانداردس_إعداد_بارسير_إعداد_بارسير_بارس_روست_إعداد": "mcp_standards.standards.config_parser.ConfigParser.parse_rust_config",
    "مكتبة_ستانداردس_إعداد_بارسير_إعداد_بارسير_بارس_كل": "mcp_standards.standards.config_parser.ConfigParser.parse_all",
    "مكتبة_ستانداردس_إعداد_بارسير_إعداد_بارسير_بارس_يديتوركونفيج": "mcp_standards.standards.config_parser.ConfigParser.parse_editorconfig",
    "مكتبة_ستانداردس_إعداد_بارسير_إعداد_بارسير_بارس_يسلينت": "mcp_standards.standards.config_parser.ConfigParser.parse_eslint",
    "مكتبة_ستانداردس_إعداد_بارسير_إعداد_بارسير_جلب_ستانداردس": "mcp_standards.standards.config_parser.ConfigParser.get_standards",
    "مكتبة_ستانداردس_ستانداردس_يكستراكتور_ستانداردس_يكستراكتور": "mcp_standards.standards.standards_extractor.StandardsExtractor",
    "مكتبة_ستانداردس_ستانداردس_يكستراكتور_ستانداردس_يكستراكتور_جلب_كونفينتيونس": "mcp_standards.standards.standards_extractor.StandardsExtractor.get_conventions",
    "مكتبة_ستانداردس_ستانداردس_يكستراكتور_ستانداردس_يكستراكتور_ديتيكت_باكاج_ماناجير": "mcp_standards.standards.standards_extractor.StandardsExtractor.detect_package_manager",
    "مكتبة_ستانداردس_ستانداردس_يكستراكتور_ستانداردس_يكستراكتور_ديتيكت_بروجيكت_نوع": "mcp_standards.standards.standards_extractor.StandardsExtractor.detect_project_type",
    "مكتبة_ستانداردس_ستانداردس_يكستراكتور_ستانداردس_يكستراكتور_ديتيكت_تيست_فراميورك": "mcp_standards.standards.standards_extractor.StandardsExtractor.detect_test_framework",
    "مكتبة_ستانداردس_ستانداردس_يكستراكتور_ستانداردس_يكستراكتور_ديتيكت_كومون_باتيرنس": "mcp_standards.standards.standards_extractor.StandardsExtractor.detect_common_patterns",
    "مكتبة_ستانداردس_ستانداردس_يكستراكتور_ستانداردس_يكستراكتور_يكستراكت_ريدم_كونفينتيونس": "mcp_standards.standards.standards_extractor.StandardsExtractor.extract_readme_conventions",
    "مكتبة_ستانداردس_ستانداردس_يكستراكتور_ستانداردس_يكستراكتور_يكستراكت_كل": "mcp_standards.standards.standards_extractor.StandardsExtractor.extract_all",
    "مكتبة_ستانداردس_ينستروكتيون_جينيراتور_ينستروكتيون_جينيراتور": "mcp_standards.standards.instruction_generator.InstructionGenerator",
    "مكتبة_ستانداردس_ينستروكتيون_جينيراتور_ينستروكتيون_جينيراتور_جينيرات_كل": "mcp_standards.standards.instruction_generator.InstructionGenerator.generate_all",
    "مكتبة_ستانداردس_ينستروكتيون_جينيراتور_ينستروكتيون_جينيراتور_جينيرات_كلاود_مد": "mcp_standards.standards.instruction_generator.InstructionGenerator.generate_claude_md",
    "مكتبة_ستانداردس_ينستروكتيون_جينيراتور_ينستروكتيون_جينيراتور_جينيرات_كوبيلوت_ينستروكتيونس": "mcp_standards.standards.instruction_generator.InstructionGenerator.generate_copilot_instructions",
    "مكتبة_ستانداردس_ينستروكتيون_جينيراتور_ينستروكتيون_جينيراتور_جينيرات_كورسور_روليس": "mcp_standards.standards.instruction_generator.InstructionGenerator.generate_cursor_rules",
    "مكتبة_ستشيما_ميجراتيون_ستشيما_ميجراتيون": "mcp_standards.schema_migration.SchemaMigration",
    "مكتبة_ستشيما_ميجراتيون_ستشيما_ميجراتيون_جلب_ستشيما_فيرسيون": "mcp_standards.schema_migration.SchemaMigration.get_schema_version",
    "مكتبة_ستشيما_ميجراتيون_ستشيما_ميجراتيون_ميجرات": "mcp_standards.schema_migration.SchemaMigration.migrate",
    "مكتبة_ستشيما_ميجراتيون_ميجرات_داتاباس": "mcp_standards.schema_migration.migrate_database",
    "مكتبة_سيرفير_كلاود_ميموري_MCP": "mcp_standards.server.ClaudeMemoryMCP",
    "مكتبة_سيرفير_مين": "mcp_standards.server.main",
    "مكتبة_موديل_راوتير_اجينتيك_فلو_ينتيجراتيون": "mcp_standards.model_router.AgenticFlowIntegration",
    "مكتبة_موديل_راوتير_اجينتيك_فلو_ينتيجراتيون_جلب_كوست_ريبورت": "mcp_standards.model_router.AgenticFlowIntegration.get_cost_report",
    "مكتبة_موديل_راوتير_اجينتيك_فلو_ينتيجراتيون_يكسيكوت_ويث_راوتينج": "mcp_standards.model_router.AgenticFlowIntegration.execute_with_routing",
    "مكتبة_موديل_راوتير_تاسك_كومبليكسيتي": "mcp_standards.model_router.TaskComplexity",
    "مكتبة_موديل_راوتير_جلب_اجينتيك_فلو_ينتيجراتيون": "mcp_standards.model_router.get_agentic_flow_integration",
    "مكتبة_موديل_راوتير_جلب_كوست_سافينجس_ريبورت": "mcp_standards.model_router.get_cost_savings_report",
    "مكتبة_موديل_راوتير_جلب_موديل_راوتير": "mcp_standards.model_router.get_model_router",
    "مكتبة_موديل_راوتير_راوت_تاسك": "mcp_standards.model_router.route_task",
    "مكتبة_موديل_راوتير_موديل_راوتير": "mcp_standards.model_router.ModelRouter",
    "مكتبة_موديل_راوتير_موديل_راوتير_جلب_موديل_فور_وبيراتيون": "mcp_standards.model_router.ModelRouter.get_model_for_operation",
    "مكتبة_موديل_راوتير_موديل_راوتير_راوت_تاسك": "mcp_standards.model_router.ModelRouter.route_task",
    "مكتبة_موديل_راوتير_موديل_راوتير_شاولد_وس_تشيب_موديل": "mcp_standards.model_router.ModelRouter.should_use_cheap_model",
    "مكتبة_موديل_راوتير_موديل_راوتير_يستيمات_سافينجس": "mcp_standards.model_router.ModelRouter.estimate_savings",
    "مكتبة_هوكس_باتيرن_يكستراكتور_باتيرن_يكستراكتور": "mcp_standards.hooks.pattern_extractor.PatternExtractor",
    "مكتبة_هوكس_باتيرن_يكستراكتور_باتيرن_يكستراكتور_جلب_ليرنيد_بريفيرينسيس": "mcp_standards.hooks.pattern_extractor.PatternExtractor.get_learned_preferences",
    "مكتبة_هوكس_باتيرن_يكستراكتور_باتيرن_يكستراكتور_يكستراكت_باتيرنس": "mcp_standards.hooks.pattern_extractor.PatternExtractor.extract_patterns",
    "مكتبة_هوكس_سيجنيفيكانك_سكورير_سيجنيفيكانك_سكورير": "mcp_standards.hooks.significance_scorer.SignificanceScorer",
    "مكتبة_هوكس_سيجنيفيكانك_سكورير_سيجنيفيكانك_سكورير_كالكولات_سيجنيفيكانك": "mcp_standards.hooks.significance_scorer.SignificanceScorer.calculate_significance",
    "مكتبة_هوكس_كابتور_هوك_كابتور_تول_يكسيكوتيون": "mcp_standards.hooks.capture_hook.capture_tool_execution",
    "مكتبة_هوكس_كابتور_هوك_هوك_كابتور_سيستيم": "mcp_standards.hooks.capture_hook.HookCaptureSystem",
    "مكتبة_هوكس_كابتور_هوك_هوك_كابتور_سيستيم_كابتور_تول_يكسيكوتيون": "mcp_standards.hooks.capture_hook.HookCaptureSystem.capture_tool_execution",
    "مكتبة_يكسبورت_ماركدون_يكسبورتير": "mcp_standards.export.MarkdownExporter",
    "مكتبة_يكسبورت_ماركدون_يكسبورتير_يكسبورت_كل": "mcp_standards.export.MarkdownExporter.export_all",
    "مكتبة_يكسبورت_يكسبورت_إلى_ماركدون": "mcp_standards.export.export_to_markdown",
    "مكتبة_ينتيليجينك_اجينت_تراكير_اجينت_بيرفورمانك_تراكير": "mcp_standards.intelligence.agent_tracker.AgentPerformanceTracker",
    "مكتبة_ينتيليجينك_اجينت_تراكير_اجينت_بيرفورمانك_تراكير_جلب_اجينت_إحصاءات": "mcp_standards.intelligence.agent_tracker.AgentPerformanceTracker.get_agent_stats",
    "مكتبة_ينتيليجينك_اجينت_تراكير_اجينت_بيرفورمانك_تراكير_جلب_اجينت_بيرفورمانك_سوماري": "mcp_standards.intelligence.agent_tracker.AgentPerformanceTracker.get_agent_performance_summary",
    "مكتبة_ينتيليجينك_اجينت_تراكير_اجينت_بيرفورمانك_تراكير_ريكوميند_اجينت": "mcp_standards.intelligence.agent_tracker.AgentPerformanceTracker.recommend_agent",
    "مكتبة_ينتيليجينك_اجينت_تراكير_اجينت_بيرفورمانك_تراكير_سجل_اجينت_يكسيكوتيون": "mcp_standards.intelligence.agent_tracker.AgentPerformanceTracker.log_agent_execution",
    "مكتبة_ينتيليجينك_تيمبورال_جراف_تيمبورال_كنوليدج_جراف": "mcp_standards.intelligence.temporal_graph.TemporalKnowledgeGraph",
    "مكتبة_ينتيليجينك_تيمبورال_جراف_تيمبورال_كنوليدج_جراف_جد_كونفليكتينج_بريفيرينسيس": "mcp_standards.intelligence.temporal_graph.TemporalKnowledgeGraph.find_conflicting_preferences",
    "مكتبة_ينتيليجينك_تيمبورال_جراف_تيمبورال_كنوليدج_جراف_جلب_بريفيرينك_هيستوري": "mcp_standards.intelligence.temporal_graph.TemporalKnowledgeGraph.get_preference_history",
    "مكتبة_ينتيليجينك_تيمبورال_جراف_تيمبورال_كنوليدج_جراف_ريكورد_بريفيرينك_تشانج": "mcp_standards.intelligence.temporal_graph.TemporalKnowledgeGraph.record_preference_change",
    "مكتبة_ينتيليجينك_تيمبورال_جراف_تيمبورال_كنوليدج_جراف_ينفاليدات_بريفيرينك": "mcp_standards.intelligence.temporal_graph.TemporalKnowledgeGraph.invalidate_preference",
    "مكتبة_ينتيليجينك_فاليداتيون_ينجين_فاليداتيون_ينجين": "mcp_standards.intelligence.validation_engine.ValidationEngine",
    "مكتبة_ينتيليجينك_فاليداتيون_ينجين_فاليداتيون_ينجين_أضف_كواليتي_جات": "mcp_standards.intelligence.validation_engine.ValidationEngine.add_quality_gate",
    "مكتبة_ينتيليجينك_فاليداتيون_ينجين_فاليداتيون_ينجين_تشيك_كواليتي_جاتيس": "mcp_standards.intelligence.validation_engine.ValidationEngine.check_quality_gates",
    "مكتبة_ينتيليجينك_فاليداتيون_ينجين_فاليداتيون_ينجين_فاليدات_سبيك": "mcp_standards.intelligence.validation_engine.ValidationEngine.validate_spec",
    "مكتبة_ينتيليجينك_فاليداتيون_ينجين_فاليداتيون_ينجين_كابتور_سبيك": "mcp_standards.intelligence.validation_engine.ValidationEngine.capture_spec",
    "مكتبة_ينتيليجينك_كلاوديمد_ماناجير_كلاود_مد_ماناجير": "mcp_standards.intelligence.claudemd_manager.ClaudeMdManager",
    "مكتبة_ينتيليجينك_كلاوديمد_ماناجير_كلاود_مد_ماناجير_بروموت_إلى_جلوبال": "mcp_standards.intelligence.claudemd_manager.ClaudeMdManager.promote_to_global",
    "مكتبة_ينتيليجينك_كلاوديمد_ماناجير_كلاود_مد_ماناجير_تشيك_فور_بروموتيون": "mcp_standards.intelligence.claudemd_manager.ClaudeMdManager.check_for_promotion",
    "مكتبة_ينتيليجينك_كلاوديمد_ماناجير_كلاود_مد_ماناجير_جينيرات_كلاوديمد_كونتينت": "mcp_standards.intelligence.claudemd_manager.ClaudeMdManager.generate_claudemd_content",
    "مكتبة_ينتيليجينك_كلاوديمد_ماناجير_كلاود_مد_ماناجير_حدّث_كلاوديمد_ملف": "mcp_standards.intelligence.claudemd_manager.ClaudeMdManager.update_claudemd_file",
    "مكتبة_ينتيليجينك_كلاوديمد_ماناجير_كلاود_مد_ماناجير_سوجيست_وبداتيس": "mcp_standards.intelligence.claudemd_manager.ClaudeMdManager.suggest_updates",
    "مكتبة_ينهانسيد_سيرفير_مين": "mcp_standards.enhanced_server.main",
    "مكتبة_ينهانسيد_سيرفير_ينهانسيد_كلاود_ميموري_MCP": "mcp_standards.enhanced_server.EnhancedClaudeMemoryMCP",
}

MCP_STANDARDS_CONSTS = {
    "مكتبة_هوكس_باتيرن_يكستراكتور_باتيرن_يكستراكتور_MAX_باتيرنس_PER_دقيقة": "mcp_standards.hooks.pattern_extractor.PatternExtractor.MAX_PATTERNS_PER_MINUTE",
    "مكتبة_هوكس_باتيرن_يكستراكتور_باتيرن_يكستراكتور_RATE_LIMIT_نافذة_ثوانٍ": "mcp_standards.hooks.pattern_extractor.PatternExtractor.RATE_LIMIT_WINDOW_SECONDS",
    "مكتبة_هوكس_سيجنيفيكانك_سكورير_سيجنيفيكانك_سكورير_MAX_تراكير_SIZE": "mcp_standards.hooks.significance_scorer.SignificanceScorer.MAX_TRACKER_SIZE",
    "مكتبة_هوكس_سيجنيفيكانك_سكورير_سيجنيفيكانك_سكورير_باتيرن_يكسبيري_HOURS": "mcp_standards.hooks.significance_scorer.SignificanceScorer.PATTERN_EXPIRY_HOURS",
    "مكتبة_ينتيليجينك_كلاوديمد_ماناجير_كلاود_مد_ماناجير_بروجيكت_تيمبلات": "mcp_standards.intelligence.claudemd_manager.ClaudeMdManager.PROJECT_TEMPLATE",
    "مكتبة_ينتيليجينك_كلاوديمد_ماناجير_كلاود_مد_ماناجير_جلوبال_تيمبلات": "mcp_standards.intelligence.claudemd_manager.ClaudeMdManager.GLOBAL_TEMPLATE",
}

IMPORT_MODULES = ['mcp_standards', 'mcp_standards.autolog', 'mcp_standards.enhanced_server', 'mcp_standards.export', 'mcp_standards.hooks.capture_hook', 'mcp_standards.hooks.pattern_extractor', 'mcp_standards.hooks.significance_scorer', 'mcp_standards.intelligence.agent_tracker', 'mcp_standards.intelligence.claudemd_manager', 'mcp_standards.intelligence.temporal_graph', 'mcp_standards.intelligence.validation_engine', 'mcp_standards.model_router', 'mcp_standards.schema_migration', 'mcp_standards.server', 'mcp_standards.standards.config_parser', 'mcp_standards.standards.instruction_generator', 'mcp_standards.standards.standards_extractor']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_standards)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_STANDARDS_HELP = [
    "# mcp_standards - مكتبة mcp_standards للغة APL",
]

_MCP_STANDARDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_standards_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_STANDARDS_CONSTS:
        return MCP_STANDARDS_CONSTS[word]
    if word in MCP_STANDARDS_FUNCS:
        return MCP_STANDARDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_STANDARDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_STANDARDS_TOKEN.sub(_mcp_standards_replace, text)
