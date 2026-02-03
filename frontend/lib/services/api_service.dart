import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/translation.dart';

class ApiService {
  // 后端API地址，根据实际情况修改
  static const String baseUrl = 'http://localhost:8000';

  // 调用翻译接口
  Future<Translation> translate(String text) async {
    final url = Uri.parse('$baseUrl/translate');
    
    final response = await http.post(
      url,
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({'text': text}),
    );

    if (response.statusCode == 200) {
      final jsonData = jsonDecode(utf8.decode(response.bodyBytes));
      return Translation.fromJson(jsonData);
    } else {
      throw Exception('翻译失败: ${response.statusCode}');
    }
  }
}

