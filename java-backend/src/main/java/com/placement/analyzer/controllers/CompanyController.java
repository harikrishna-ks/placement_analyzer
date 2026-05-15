package com.placement.analyzer.controllers;

import com.placement.analyzer.models.Company;
import com.placement.analyzer.repositories.CompanyRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/companies")
public class CompanyController {

    @Autowired
    private CompanyRepository companyRepository;

    @GetMapping
    public List<Company> getAllCompanies() {
        return companyRepository.findAll();
    }

    @GetMapping("/{id}")
    public ResponseEntity<Company> getCompanyById(@PathVariable String id) {
        return companyRepository.findById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }
    
    @PostMapping("/init")
    public ResponseEntity<?> initData() {
        if (companyRepository.count() == 0) {
            Company tcs = new Company();
            tcs.setName("TCS");
            tcs.setIndustry("IT Services");
            tcs.setDescription("Tata Consultancy Services - India's largest IT company");
            tcs.setEligibleCgpa(6.0);
            tcs.setSalaryPackage("₹3.6-4.5 LPA");
            tcs.setEligibleBranches("CSE, IT, ECE");
            tcs.setPreparationTips("Strong in C++, Java, SQL.");
            
            Company.InterviewQuestion q1 = new Company.InterviewQuestion();
            q1.setYear(2025);
            q1.setQuestion("What is the difference between C and C++?");
            q1.setDifficulty("Easy");
            tcs.setInterviewQuestions(List.of(q1));
            
            companyRepository.save(tcs);
            return ResponseEntity.ok("Sample data initialized");
        }
        return ResponseEntity.ok("Data already exists");
    }
}
