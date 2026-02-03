import 'dart:convert';

class Translation {
  final String translation;
  final List<String> keywords;

  Translation({
    required this.translation,
    required this.keywords,
  });

  // 从JSON创建对象
  factory Translation.fromJson(Map<String, dynamic> json) {
    return Translation(
      translation: json['translation'] as String,
      keywords: List<String>.from(json['keywords'] as List),
    );
  }

  // 转换为JSON
  Map<String, dynamic> toJson() {
    return {
      'translation': translation,
      'keywords': keywords,
    };
  }
}

