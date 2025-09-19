$(document).ready(function() {
    let cart = [];

    function updateCartTable() {
        let tbody = $('#cartTable tbody');
        tbody.empty();
        let total = 0;

        cart.forEach((item, index) => {
            let itemTotal = item.price * item.qty;
            total += itemTotal;
            tbody.append(`
                <tr>
                    <td>${item.name}</td>
                    <td><input type="number" class="qty" data-index="${index}" value="${item.qty}" min="1" /></td>
                    <td>RM${item.price.toFixed(2)}</td>
                    <td>RM${itemTotal.toFixed(2)}</td>
                    <td><button class="remove-item" data-index="${index}">Remove</button></td>
                </tr>
            `);
        });

        $('#cartTotal').text(total.toFixed(2));
    }

    // Add product to cart
    $('.product-card').click(function() {
        let id = $(this).data('id');
        let name = $(this).data('name');
        let price = parseFloat($(this).data('price'));
        
        let found = cart.find(item => item.id === id);
        if (found) {
            found.qty += 1;
        } else {
            cart.push({id, name, price, qty: 1});
        }
        updateCartTable();
    });

    // Remove item from cart
    $(document).on('click', '.remove-item', function() {
        let index = $(this).data('index');
        cart.splice(index, 1);
        updateCartTable();
    });

    // Update quantity
    $(document).on('change', '.qty', function() {
        let index = $(this).data('index');
        cart[index].qty = parseInt($(this).val());
        updateCartTable();
    });

    // Checkout
    $('#checkoutBtn').click(function() {
        let tendered = parseFloat($('#tendered').val());
        let paymentType = $('#paymentType').val();
        let total = parseFloat($('#cartTotal').text());

        if (!tendered || tendered < total) {
            alert('Insufficient amount tendered!');
            return;
        }

        $.ajax({
            url: '/pos/checkout',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({cart, tendered, paymentType}),
            success: function(res) {
                alert('Transaction successful!');
                cart = [];
                updateCartTable();
                $('#tendered').val('');
            }
        });
    });

    // Search product
    $('#searchProduct').on('keyup', function() {
        let value = $(this).val().toLowerCase();
        $('.product-card').filter(function() {
            $(this).toggle($(this).data('name').toLowerCase().includes(value));
        });
    });
});

$(document).ready(function() {
    $(".category-btn").click(function() {
        const category = $(this).data("category");

        if (category === "all") {
            $(".product-card").show();
        } else {
            $(".product-card").hide();
            $(`.product-card[data-category='${category}']`).show();
        }
    });
});

