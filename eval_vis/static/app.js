/**
 * QA Visualization Web Application
 */

class QAVisualizer {
    constructor() {
        this.currentIndex = 0;
        this.currentPage = 0;
        this.itemsPerPage = 20;
        this.filteredItems = [];
        this.allItems = [];
        this.statistics = null;
        this.categories = [];
        this.datasets = [];
        
        this.initializeElements();
        this.attachEventListeners();
    }

    initializeElements() {
        // Load section
        this.jsonPathInput = document.getElementById('json-path');
        this.basePathInput = document.getElementById('base-path');
        this.formatSelect = document.getElementById('format');
        this.limitInput = document.getElementById('limit');
        this.loadBtn = document.getElementById('load-btn');
        this.loadStatus = document.getElementById('load-status');

        // Filter section
        this.categoryFilter = document.getElementById('category-filter');
        this.datasetFilter = document.getElementById('dataset-filter');
        this.searchInput = document.getElementById('search-input');

        // Sections
        this.filtersSection = document.getElementById('filters-section');
        this.statsSection = document.getElementById('stats-section');
        this.listSection = document.getElementById('list-section');
        this.detailSection = document.getElementById('detail-section');
        this.welcomeSection = document.getElementById('welcome-section');

        // List elements
        this.itemsList = document.getElementById('items-list');
        this.itemCount = document.getElementById('item-count');
        this.pageInfo = document.getElementById('page-info');
        this.prevBtn = document.getElementById('prev-btn');
        this.nextBtn = document.getElementById('next-btn');

        // Detail elements
        this.detailQuestion = document.getElementById('detail-question');
        this.imagesContainer = document.getElementById('images-container');
        this.optionsContainer = document.getElementById('options-container');
        this.detailAnswer = document.getElementById('detail-answer');
        this.detailCategory = document.getElementById('detail-category');
        this.detailDataset = document.getElementById('detail-dataset');
        this.detailImageCount = document.getElementById('detail-image-count');
        this.itemIndexInfo = document.getElementById('item-index-info');
        this.backBtn = document.getElementById('back-btn');
        this.prevItemBtn = document.getElementById('prev-item-btn');
        this.nextItemBtn = document.getElementById('next-item-btn');

        // Stats
        this.statsContent = document.getElementById('stats-content');
    }

    attachEventListeners() {
        this.loadBtn.addEventListener('click', () => this.loadData());
        this.prevBtn.addEventListener('click', () => this.previousPage());
        this.nextBtn.addEventListener('click', () => this.nextPage());
        this.backBtn.addEventListener('click', () => this.showListView());
        this.prevItemBtn.addEventListener('click', () => this.previousItem());
        this.nextItemBtn.addEventListener('click', () => this.nextItem());

        this.categoryFilter.addEventListener('change', () => this.applyFilters());
        this.datasetFilter.addEventListener('change', () => this.applyFilters());
        this.searchInput.addEventListener('input', () => this.applyFilters());

        // Enter key for search
        this.searchInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.applyFilters();
            }
        });
    }

    async loadData() {
        const jsonPath = this.jsonPathInput.value.trim();
        const basePath = this.basePathInput.value.trim();
        const format = this.formatSelect.value;
        const limit = this.limitInput.value ? parseInt(this.limitInput.value) : null;

        if (!jsonPath) {
            this.showStatus('请输入JSON文件路径', 'error');
            return;
        }

        this.loadBtn.disabled = true;
        this.showStatus('加载中...', 'info');

        try {
            const response = await fetch('/api/load', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    json_path: jsonPath,
                    base_path: basePath,
                    format: format,
                    limit: limit,
                }),
            });

            const data = await response.json();

            if (!data.success) {
                this.showStatus(`加载失败: ${data.error}`, 'error');
                this.loadBtn.disabled = false;
                return;
            }

            this.categories = data.categories;
            this.datasets = data.datasets;
            this.statistics = data.statistics;

            this.showStatus(`成功加载 ${data.total_items} 项数据`, 'success');
            this.loadBtn.disabled = false;

            // Update UI
            this.updateFilters();
            this.displayStatistics();
            this.loadItems();

            // Show sections
            this.filtersSection.style.display = 'block';
            this.statsSection.style.display = 'block';
            this.listSection.style.display = 'block';
            this.welcomeSection.style.display = 'none';

        } catch (error) {
            this.showStatus(`错误: ${error.message}`, 'error');
            this.loadBtn.disabled = false;
        }
    }

    updateFilters() {
        // Update category filter
        this.categoryFilter.innerHTML = '<option value="">全部</option>';
        this.categories.forEach(cat => {
            const option = document.createElement('option');
            option.value = cat;
            option.textContent = cat;
            this.categoryFilter.appendChild(option);
        });

        // Update dataset filter
        this.datasetFilter.innerHTML = '<option value="">全部</option>';
        this.datasets.forEach(ds => {
            const option = document.createElement('option');
            option.value = ds;
            option.textContent = ds;
            this.datasetFilter.appendChild(option);
        });
    }

    displayStatistics() {
        if (!this.statistics) return;

        const stats = this.statistics;
        let html = '';

        // Total items
        html += `
            <div class="stat-item">
                <div class="stat-label">总项数</div>
                <div class="stat-value">${stats.total_items}</div>
            </div>
        `;

        // Categories
        html += `
            <div class="stat-item secondary">
                <div class="stat-label">类别数</div>
                <div class="stat-value">${stats.categories.count}</div>
            </div>
        `;

        // Datasets
        html += `
            <div class="stat-item">
                <div class="stat-label">数据集数</div>
                <div class="stat-value">${stats.datasets.count}</div>
            </div>
        `;

        // Average question length
        const avgLen = stats.question_length.mean ? stats.question_length.mean.toFixed(0) : 'N/A';
        html += `
            <div class="stat-item secondary">
                <div class="stat-label">平均问题长度</div>
                <div class="stat-value">${avgLen}</div>
            </div>
        `;

        // Category distribution with progress bars
        html += '<div style="grid-column: 1 / -1; margin-top: 1.5rem;"><h4 style="margin-bottom: 1rem; color: var(--dark-color);">📊 类别分布</h4>';
        html += '<div class="distribution-container">';
        for (const [cat, count] of Object.entries(stats.categories.distribution)) {
            const percentage = ((count / stats.total_items) * 100).toFixed(1);
            const hue = Math.random() * 360;
            html += `
                <div class="distribution-item">
                    <div class="distribution-header">
                        <span class="distribution-label">${cat}</span>
                        <span class="distribution-count">${count} (${percentage}%)</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: ${percentage}%; background: hsl(${hue}, 70%, 60%);"></div>
                    </div>
                </div>
            `;
        }
        html += '</div></div>';

        // Dataset distribution with progress bars
        html += '<div style="grid-column: 1 / -1; margin-top: 1.5rem;"><h4 style="margin-bottom: 1rem; color: var(--dark-color);">📁 数据集分布</h4>';
        html += '<div class="distribution-container">';
        for (const [ds, count] of Object.entries(stats.datasets.distribution)) {
            const percentage = ((count / stats.total_items) * 100).toFixed(1);
            const hue = Math.random() * 360;
            html += `
                <div class="distribution-item">
                    <div class="distribution-header">
                        <span class="distribution-label">${ds}</span>
                        <span class="distribution-count">${count} (${percentage}%)</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: ${percentage}%; background: hsl(${hue}, 70%, 60%);"></div>
                    </div>
                </div>
            `;
        }
        html += '</div></div>';

        this.statsContent.innerHTML = html;
    }

    async loadItems() {
        try {
            // Load all items without limit
            const response = await fetch('/api/items?limit=10000');
            const data = await response.json();

            if (data.success) {
                this.allItems = data.items;
                this.filteredItems = [...this.allItems];
                this.currentPage = 0;
                this.displayItems();
                console.log(`Loaded ${this.allItems.length} items`);
            }
        } catch (error) {
            console.error('Error loading items:', error);
        }
    }

    applyFilters() {
        const category = this.categoryFilter.value;
        const dataset = this.datasetFilter.value;
        const searchQuery = this.searchInput.value.toLowerCase();

        this.filteredItems = this.allItems.filter(item => {
            const matchCategory = !category || item.category === category;
            const matchDataset = !dataset || item.dataset === dataset;
            const matchSearch = !searchQuery || item.question.toLowerCase().includes(searchQuery);

            return matchCategory && matchDataset && matchSearch;
        });

        this.currentPage = 0;
        this.displayItems();
    }

    displayItems() {
        const start = this.currentPage * this.itemsPerPage;
        const end = start + this.itemsPerPage;
        const pageItems = this.filteredItems.slice(start, end);

        this.itemsList.innerHTML = '';

        pageItems.forEach((item, idx) => {
            const card = document.createElement('div');
            card.className = 'item-card';
            card.innerHTML = `
                <div class="item-card-title">${this.escapeHtml(item.question)}</div>
                <div class="item-card-meta">
                    <span>📁 ${item.category}</span>
                    <span>📊 ${item.dataset}</span>
                    <span>🖼️ ${item.num_images} 图</span>
                </div>
            `;
            card.addEventListener('click', () => this.showItemDetail(item.index));
            this.itemsList.appendChild(card);
        });

        this.itemCount.textContent = this.filteredItems.length;
        this.pageInfo.textContent = `第 ${this.currentPage + 1} 页`;

        this.prevBtn.disabled = this.currentPage === 0;
        this.nextBtn.disabled = end >= this.filteredItems.length;
    }

    previousPage() {
        if (this.currentPage > 0) {
            this.currentPage--;
            this.displayItems();
        }
    }

    nextPage() {
        const maxPage = Math.ceil(this.filteredItems.length / this.itemsPerPage);
        if (this.currentPage < maxPage - 1) {
            this.currentPage++;
            this.displayItems();
        }
    }

    async showItemDetail(index) {
        try {
            const response = await fetch(`/api/item/${index}`);
            const data = await response.json();

            if (!data.success) {
                this.showStatus('加载详情失败', 'error');
                return;
            }

            this.currentIndex = index;
            this.displayItemDetail(data);

            // Switch to detail view
            this.listSection.style.display = 'none';
            this.detailSection.style.display = 'block';

        } catch (error) {
            console.error('Error loading item detail:', error);
            this.showStatus('加载详情失败', 'error');
        }
    }

    displayItemDetail(data) {
        // Question
        this.detailQuestion.textContent = data.question;

        // Images
        this.imagesContainer.innerHTML = '';
        data.images.forEach((img, idx) => {
            const div = document.createElement('div');
            div.className = 'image-item';

            if (img.exists && img.data) {
                div.innerHTML = `
                    <img src="${img.data}" alt="Option ${String.fromCharCode(65 + idx)}">
                    <div class="image-label">选项 ${String.fromCharCode(65 + idx)}</div>
                `;
            } else {
                div.className = 'image-item no-image';
                div.innerHTML = `<div>图片不存在<br>${this.escapeHtml(img.path)}</div>`;
            }

            this.imagesContainer.appendChild(div);
        });

        // Options
        this.optionsContainer.innerHTML = '';
        data.options.forEach((option, idx) => {
            const label = String.fromCharCode(65 + idx);
            const isCorrect = label === data.answer;
            const div = document.createElement('div');
            div.className = `option-item ${isCorrect ? 'correct' : ''}`;
            div.innerHTML = `
                <div class="option-label">${label}</div>
                <div class="option-text">${this.escapeHtml(option)}</div>
            `;
            this.optionsContainer.appendChild(div);
        });

        // Answer
        this.detailAnswer.textContent = data.answer;

        // Metadata
        this.detailCategory.textContent = data.category;
        this.detailDataset.textContent = data.dataset;
        this.detailImageCount.textContent = data.images.length;

        // Item index
        this.itemIndexInfo.textContent = `${this.currentIndex + 1} / ${this.allItems.length}`;

        // Update navigation buttons
        this.prevItemBtn.disabled = this.currentIndex === 0;
        this.nextItemBtn.disabled = this.currentIndex >= this.allItems.length - 1;
    }

    previousItem() {
        if (this.currentIndex > 0) {
            this.showItemDetail(this.currentIndex - 1);
        }
    }

    nextItem() {
        if (this.currentIndex < this.allItems.length - 1) {
            this.showItemDetail(this.currentIndex + 1);
        }
    }

    showListView() {
        this.detailSection.style.display = 'none';
        this.listSection.style.display = 'block';
    }

    showStatus(message, type) {
        this.loadStatus.textContent = message;
        this.loadStatus.className = `status-message ${type}`;
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.visualizer = new QAVisualizer();
});
