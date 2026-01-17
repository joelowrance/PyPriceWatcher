document.addEventListener('DOMContentLoaded', () => {
    const productContainer = document.getElementById('product-container');
    const addProductForm = document.getElementById('add-product-form');
    const checkAllBtn = document.getElementById('check-all-btn');
    const productCountBadge = document.getElementById('product-count');
    const themeToggleBtn = document.getElementById('theme-toggle');

    // Theme Management
    const savedTheme = localStorage.getItem('theme') || 'dark';
    document.documentElement.setAttribute('data-theme', savedTheme);
    updateThemeIcon(savedTheme);

    themeToggleBtn.addEventListener('click', () => {
        const currentTheme = document.documentElement.getAttribute('data-theme');
        const newTheme = currentTheme === 'light' ? 'dark' : 'light';

        document.documentElement.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);
        updateThemeIcon(newTheme);
    });

    function updateThemeIcon(theme) {
        const icon = themeToggleBtn.querySelector('i');
        if (theme === 'light') {
            icon.className = 'fas fa-sun';
        } else {
            icon.className = 'fas fa-moon';
        }
    }

    // Load initial data
    fetchProducts();

    // Handle Form Submit
    addProductForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const btn = addProductForm.querySelector('button[type="submit"]');
        const originalBtnContent = btn.innerHTML;
        btn.disabled = true;
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Adding...';

        const name = document.getElementById('product-name').value;
        const url = document.getElementById('product-url').value;
        const targetPrice = document.getElementById('target-price').value;

        try {
            const response = await fetch('/api/products', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ name, url, target_price: targetPrice }),
            });

            if (response.ok) {
                addProductForm.reset();
                fetchProducts();
            } else {
                alert('Failed to add product');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Error adding product');
        } finally {
            btn.disabled = false;
            btn.innerHTML = originalBtnContent;
        }
    });

    // Handle Check Prices
    checkAllBtn.addEventListener('click', async () => {
        const icon = checkAllBtn.querySelector('i');
        const textSpan = checkAllBtn.querySelector('span');

        icon.classList.add('loading');
        textSpan.textContent = 'Checking...';
        checkAllBtn.disabled = true;

        try {
            await fetch('/api/check_prices', { method: 'POST' });
            fetchProducts();
        } catch (error) {
            console.error('Error checking prices:', error);
        } finally {
            icon.classList.remove('loading');
            textSpan.textContent = 'Check Prices';
            checkAllBtn.disabled = false;
        }
    });

    // Fetch and Display Products
    async function fetchProducts() {
        try {
            const response = await fetch('/api/products');
            const products = await response.json();
            updateProductCount(products.length);
            renderProducts(products);
        } catch (error) {
            console.error('Error loading products:', error);
        }
    }

    function updateProductCount(count) {
        if (productCountBadge) {
            productCountBadge.textContent = `${count} Item${count !== 1 ? 's' : ''}`;
        }
    }

    function renderProducts(products) {
        productContainer.innerHTML = '';

        if (products.length === 0) {
            productContainer.innerHTML = `
                <div style="grid-column: 1/-1; text-align: center; padding: 40px; color: var(--text-secondary);">
                    <i class="fas fa-search" style="font-size: 3rem; margin-bottom: 20px; opacity: 0.5;"></i>
                    <p>No products being watched yet.</p>
                </div>`;
            return;
        }

        products.forEach(product => {
            const currentPrice = product.current_price !== null ? `$${product.current_price.toFixed(2)}` : '---';
            const isDeal = product.current_price !== null && product.current_price <= product.target_price;
            const priceClass = isDeal ? 'deal' : 'no-deal';
            const lastChecked = product.last_checked ? new Date(product.last_checked).toLocaleDateString() + ' ' + new Date(product.last_checked).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : 'Never';

            const card = document.createElement('div');
            card.className = 'product-card';
            card.innerHTML = `
                <div class="product-header">
                    <h3 title="${product.name}">${product.name}</h3>
                    <button class="btn danger" onclick="deleteProduct(${product.id}, this)" title="Delete Product">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
                
                <div class="prices-container">
                    <div class="price-box">
                        <span class="label">Target Price</span>
                        <span class="amount">$${product.target_price.toFixed(2)}</span>
                    </div>
                    <div class="price-box" style="text-align: right;">
                        <span class="label">Current Price</span>
                        <span class="amount ${priceClass}">${currentPrice}</span>
                    </div>
                </div>

                <div class="product-meta">
                    <span><i class="far fa-clock"></i> ${lastChecked}</span>
                    <a href="${product.url}" target="_blank">
                        View Product <i class="fas fa-external-link-alt"></i>
                    </a>
                </div>
            `;
            productContainer.appendChild(card);
        });
    }

    // Expose delete function to window
    window.deleteProduct = async (id, btn) => {
        // Initial click - change state
        if (!btn.classList.contains('confirming')) {
            btn.classList.add('confirming');
            const originalContent = btn.innerHTML;
            btn.innerHTML = '<i class="fas fa-check"></i>';
            btn.style.background = 'rgba(16, 185, 129, 0.2)';
            btn.style.color = '#10b981';

            // Reset after 3 seconds if not clicked again
            setTimeout(() => {
                btn.classList.remove('confirming');
                btn.innerHTML = originalContent;
                btn.style.background = '';
                btn.style.color = '';
            }, 3000);
            return;
        }

        // Second click - actually delete
        try {
            btn.disabled = true;
            btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';

            const response = await fetch(`/api/products/${id}`, {
                method: 'DELETE'
            });
            if (response.ok) {
                fetchProducts();
            } else {
                console.error('Failed to delete');
                fetchProducts();
            }
        } catch (error) {
            console.error('Error deleting product:', error);
            fetchProducts();
        }
    };
});
