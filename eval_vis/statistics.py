"""
Statistics Calculator for QA datasets
Computes various metrics and statistics
"""

from typing import Dict, List, Any, Counter as CounterType
from collections import Counter
import json


class StatisticsCalculator:
    """Calculate statistics for QA datasets"""
    
    def __init__(self):
        self.total_items = 0
        self.categories = Counter()
        self.datasets = Counter()
        self.answer_distribution = Counter()
        self.options_count_distribution = Counter()
        self.question_lengths = []
        self.category_stats = {}
        self.dataset_stats = {}
    
    def add_item(self, item: Dict[str, Any]) -> None:
        """Add an item to statistics"""
        self.total_items += 1
        
        # Category statistics
        category = item.get('category', 'unknown')
        self.categories[category] += 1
        
        # Dataset statistics
        dataset = item.get('dataset', 'unknown')
        self.datasets[dataset] += 1
        
        # Answer distribution
        answer = item.get('answer', 'unknown')
        self.answer_distribution[answer] += 1
        
        # Options count
        num_options = len(item.get('options', []))
        self.options_count_distribution[num_options] += 1
        
        # Question length
        question = item.get('question', '')
        self.question_lengths.append(len(question))
    
    def compute_statistics(self) -> Dict[str, Any]:
        """Compute all statistics"""
        stats = {
            'total_items': self.total_items,
            'categories': {
                'count': len(self.categories),
                'distribution': dict(self.categories),
            },
            'datasets': {
                'count': len(self.datasets),
                'distribution': dict(self.datasets),
            },
            'answer_distribution': dict(self.answer_distribution),
            'options_distribution': dict(self.options_count_distribution),
            'question_length': self._compute_length_stats(),
        }
        
        # Category-wise statistics
        stats['category_stats'] = self._compute_category_stats()
        
        # Dataset-wise statistics
        stats['dataset_stats'] = self._compute_dataset_stats()
        
        return stats
    
    def _compute_length_stats(self) -> Dict[str, Any]:
        """Compute question length statistics"""
        if not self.question_lengths:
            return {}
        
        lengths = sorted(self.question_lengths)
        n = len(lengths)
        
        return {
            'min': min(lengths),
            'max': max(lengths),
            'mean': sum(lengths) / n,
            'median': lengths[n // 2],
            'total_chars': sum(lengths),
        }
    
    def _compute_category_stats(self) -> Dict[str, Dict[str, Any]]:
        """Compute per-category statistics"""
        stats = {}
        for category, count in self.categories.items():
            stats[category] = {
                'count': count,
                'percentage': (count / self.total_items * 100) if self.total_items > 0 else 0,
            }
        return stats
    
    def _compute_dataset_stats(self) -> Dict[str, Dict[str, Any]]:
        """Compute per-dataset statistics"""
        stats = {}
        for dataset, count in self.datasets.items():
            stats[dataset] = {
                'count': count,
                'percentage': (count / self.total_items * 100) if self.total_items > 0 else 0,
            }
        return stats
    
    def get_summary(self) -> str:
        """Get human-readable summary"""
        stats = self.compute_statistics()
        
        summary = f"""
=== QA Dataset Statistics ===
Total Items: {stats['total_items']}

Categories: {stats['categories']['count']}
{self._format_distribution(stats['categories']['distribution'])}

Datasets: {stats['datasets']['count']}
{self._format_distribution(stats['datasets']['distribution'])}

Answer Distribution:
{self._format_distribution(stats['answer_distribution'])}

Options Distribution:
{self._format_distribution(stats['options_distribution'])}

Question Length Statistics:
{self._format_length_stats(stats['question_length'])}
"""
        return summary
    
    @staticmethod
    def _format_distribution(dist: Dict[str, int]) -> str:
        """Format distribution for display"""
        lines = []
        for key, value in sorted(dist.items(), key=lambda x: x[1], reverse=True):
            lines.append(f"  {key}: {value}")
        return '\n'.join(lines)
    
    @staticmethod
    def _format_length_stats(stats: Dict[str, Any]) -> str:
        """Format length statistics for display"""
        if not stats:
            return "  No data"
        
        lines = [
            f"  Min: {stats.get('min', 'N/A')}",
            f"  Max: {stats.get('max', 'N/A')}",
            f"  Mean: {stats.get('mean', 'N/A'):.2f}",
            f"  Median: {stats.get('median', 'N/A')}",
        ]
        return '\n'.join(lines)
