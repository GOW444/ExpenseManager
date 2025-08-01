package com.abhi.ExpenseManager.controller;

import com.abhi.ExpenseManager.model.Expense;
import com.abhi.ExpenseManager.repository.ExpenseRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.time.Year;

import java.util.List;
import java.util.Optional;

@RestController
@RequestMapping("/api/expenses")
public class ExpenseController {
    @Autowired
    private ExpenseRepository expenseRepository;

    @GetMapping("/all")
    public List<Expense> getAllExpenses(){
        return expenseRepository.findAll();
    }

    @GetMapping("/month")
    public List<Expense> getExpenseByMonth(@RequestParam Integer month){
        return expenseRepository.findByMonth(month);
    }

    @GetMapping("/year")
    public List<Expense> getExpenseByYear(@RequestParam Integer year) {
        return expenseRepository.findByYear(year);
    }

    @PostMapping("/create")
    public Expense createExpense(@RequestBody Expense expense) {
        return expenseRepository.save(expense);
    }

    @PutMapping("/update/{id}")
    public ResponseEntity<?> updateExpense(@PathVariable Long id, @RequestBody Expense newExpense) {
        Optional<Expense> optionalExpense = expenseRepository.findById(id);
        if (optionalExpense.isPresent()) {
            Expense expense = optionalExpense.get();
            // Update fields
            expense.setPrice(newExpense.getPrice());
            expense.setTitle(newExpense.getTitle());
            expense.setDate(newExpense.getDate());
            expense.setMonth(newExpense.getMonth());
            expense.setYear(newExpense.getYear());
            expense.setCategory(newExpense.getCategory());
            return ResponseEntity.ok(expenseRepository.save(expense));
        } else {
            return ResponseEntity.status(404).body("Expense not found with id " + id);
        }
    }

    @DeleteMapping("/delete/{id}")
    public ResponseEntity<String> deleteExpense(@PathVariable Long id) {
        if (expenseRepository.existsById(id)) {
            expenseRepository.deleteById(id);
            return ResponseEntity.ok("Deleted successfully!");
        } else {
            return ResponseEntity.status(404).body("Expense not found with id " + id);
        }
    }

    @GetMapping("/month-year")
    public List<Expense> getExpensesByMonthAndYear(
            @RequestParam Integer month,
            @RequestParam(required = false) Integer year
    ) {
        if (year == null) {
            year = Year.now().getValue(); // current year
        }
        return expenseRepository.findByMonthAndYear(month, year);
    }


}
