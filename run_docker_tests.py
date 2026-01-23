#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Comprehensive Restaurant System Test Report Generator
Tests all Docker-based services and API endpoints
"""

import requests
import json
import subprocess
from datetime import datetime

class TestReport:
    def __init__(self):
        self.results = []
        self.passed = 0
        self.failed = 0
        
    def test(self, name, url, method='GET', expected_status=200, data=None):
        """Test an endpoint"""
        try:
            if method == 'GET':
                resp = requests.get(url, timeout=5)
            elif method == 'POST':
                resp = requests.post(url, json=data, timeout=5)
            
            passed = resp.status_code == expected_status
            status = "✅ PASS" if passed else "❌ FAIL"
            
            self.results.append({
                'name': name,
                'url': url,
                'status': resp.status_code,
                'expected': expected_status,
                'result': status,
                'response': resp.text[:200] if resp.text else ""
            })
            
            if passed:
                self.passed += 1
            else:
                self.failed += 1
                
            print(f"{status} | {name}")
            return passed
        except Exception as e:
            self.results.append({
                'name': name,
                'url': url,
                'error': str(e),
                'result': "❌ ERROR"
            })
            self.failed += 1
            print(f"❌ ERROR | {name}: {e}")
            return False
    
    def generate_report(self):
        """Generate full report"""
        report = f"""# 🧪 Restaurant System - Comprehensive Test Report
**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 📊 Test Summary
- ✅ Passed: {self.passed}
- ❌ Failed: {self.failed}
- 📈 Total: {self.passed + self.failed}
- 📊 Success Rate: {(self.passed/(self.passed + self.failed)*100):.1f}%

## 🐳 Docker Services Status

### Container Health
"""
        # Check docker containers
        try:
            result = subprocess.run(['docker-compose', 'ps', '--format', 'json'], 
                                  capture_output=True, text=True, cwd='c:\\Restaurant_system')
            containers = json.loads(result.stdout)
            report += "\n| Container | Status | Ports |\n|-----------|--------|-------|\n"
            for c in containers:
                status = "✅ UP" if c.get('State') == 'running' else "❌ DOWN"
                report += f"| {c.get('Service', 'N/A')} | {status} | {c.get('Publishers', 'N/A')} |\n"
        except Exception as e:
            report += f"\n⚠️ Could not get container status: {e}\n"
        
        report += "\n## 🔗 API Endpoints Tested\n\n"
        report += "| Test Name | URL | Expected | Actual | Result |\n"
        report += "|-----------|-----|----------|--------|--------|\n"
        
        for test in self.results:
            exp_status = test.get('expected', 'N/A')
            actual = test.get('status', test.get('error', 'ERROR'))
            result = test.get('result', '❌ UNKNOWN')
            report += f"| {test['name']} | `{test['url']}` | {exp_status} | {actual} | {result} |\n"
        
        report += "\n## 📋 Detailed Test Results\n\n"
        for i, test in enumerate(self.results, 1):
            report += f"### Test {i}: {test['name']}\n"
            report += f"- **URL:** `{test['url']}`\n"
            report += f"- **Status:** {test.get('result', '❌ ERROR')}\n"
            if test.get('response'):
                report += f"- **Response Sample:** `{test['response']}`\n"
            if test.get('error'):
                report += f"- **Error:** `{test['error']}`\n"
            report += "\n"
        
        return report

if __name__ == '__main__':
    print("🧪 Starting comprehensive system tests...")
    print("=" * 60)
    
    tester = TestReport()
    
    # Test Docker Services
    print("\n🔷 Testing Docker Services")
    print("-" * 60)
    tester.test("Web Server (PHP)", "http://localhost:8080/", expected_status=200)
    tester.test("phpMyAdmin", "http://localhost:8081/", expected_status=200)
    tester.test("Flask API", "http://localhost:5000/api/test", expected_status=200)
    
    # Test API Endpoints
    print("\n🔷 Testing API Endpoints")
    print("-" * 60)
    tester.test("API Test", "http://localhost:5000/api/test", expected_status=200)
    tester.test("Menu Items", "http://localhost:5000/api/menu/items", expected_status=200)
    tester.test("Auth Login (POST)", "http://localhost:5000/api/auth/login", 
                method='POST', expected_status=400, data={'username': 'test', 'password': 'test'})
    tester.test("Auth Register (POST)", "http://localhost:5000/api/auth/register",
                method='POST', expected_status=200, data={'username': 'test'})
    
    # Test Frontend Routes
    print("\n🔷 Testing Frontend Routes")
    print("-" * 60)
    tester.test("Login Page", "http://localhost:8080/login.html", expected_status=200)
    tester.test("Dashboard", "http://localhost:8080/dashboard.html", expected_status=200)
    tester.test("Settings", "http://localhost:8080/settings.html", expected_status=200)
    tester.test("Register", "http://localhost:8080/register.html", expected_status=200)
    
    # Generate report
    print("\n" + "=" * 60)
    report = tester.generate_report()
    
    # Save report
    report_path = 'c:\\Restaurant_system\\DOCKER_TEST_REPORT.md'
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n✅ Report saved to: {report_path}")
    print(f"\n📊 Summary: {tester.passed}/{tester.passed + tester.failed} tests passed")
