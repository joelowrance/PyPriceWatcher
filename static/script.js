document.addEventListener('DOMContentLoaded', () => {
    const productContainer = document.getElementById('product-container');
    const addProductForm = document.getElementById('add-product-form');
    const checkAllBtn = document.getElementById('check-all-btn');

    // Load initial data
    fetchProducts();

    // Handle Form Submit
    addProductForm.addEventListener('submit', async (e) => {
        e.preventDefault();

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
        }
    });

    // Handle Check Prices
    checkAllBtn.addEventListener('click', async () => {
        const icon = checkAllBtn.querySelector('i');
        icon.classList.add('loading');
        checkAllBtn.disabled = true;

        try {
            await fetch('/api/check_prices', { method: 'POST' });
            fetchProducts();
        } catch (error) {
            console.error('Error checking prices:', error);
        } finally {
            icon.classList.remove('loading');
            checkAllBtn.disabled = false;
        }
    });

    // Fetch and Display Products
    async function fetchProducts() {
        try {
            const response = await fetch('/api/products');
            const products = await response.json();
            renderProducts(products);
        } catch (error) {
            console.error('Error loading products:', error);
        }
    }

    function renderProducts(products) {
        productContainer.innerHTML = '';

        if (products.length === 0) {
            productContainer.innerHTML = '<p style="grid-column: 1/-1; text-align: center; color: var(--text-secondary);">No products being watched yet. Add one above!</p>';
            return;
        }

        products.forEach(product => {
            const currentPrice = product.current_price !== null ? `$${product.current_price}` : '---';
            const priceClass = (product.current_price !== null && product.current_price <= product.target_price) ? 'deal' : 'no-deal';
            const lastChecked = product.last_checked ? new Date(product.last_checked).toLocaleString() : 'Never';

            const card = document.createElement('div');
            card.className = 'product-card';
            card.innerHTML = `
                <div class="product-header">
                    <h3 title="${product.name}">${product.name}</h3>
                    <button class="btn danger" onclick="deleteProduct(${product.id}, this)">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
                <div class="prices">
                    <div class="price-item">
                        <span class="label">Target</span>
                        <span class="value">$${product.target_price}</span>
                    </div>
                    <div class="price-item">
                        <span class="label">Current</span>
                        <span class="value current-price ${priceClass}">${currentPrice}</span>
                    </div>
                </div>
                <div class="meta">
                    <span><i class="far fa-clock"></i> ${lastChecked}</span>
                    <a href="${product.url}" target="_blank" style="color: var(--accent);"><i class="fas fa-external-link-alt"></i> Link</a>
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

            // Reset after 3 seconds if not clicked again
            setTimeout(() => {
                btn.classList.remove('confirming');
                btn.innerHTML = originalContent;
            }, 3000);
            return;
        }

        // Second click - actually delete
        try {
            // Show loading state
            btn.disabled = true;
            btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';

            const response = await fetch(`/api/products/${id}`, {
                method: 'DELETE'
            });
            if (response.ok) {
                fetchProducts();
            } else {
                // Determine if we should revert button state here or just reload products
                console.error('Failed to delete');
                fetchProducts();
            }
        } catch (error) {
            console.error('Error deleting product:', error);
            fetchProducts();
        }
    };
});
