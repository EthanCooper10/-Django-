/**
 * 网络招聘数据可视化分析系统 - 主要JavaScript文件
 */

// 等待DOM加载完成
$(document).ready(function() {
    console.log('招聘数据分析系统已加载');
    
    // 初始化工具提示
    $('[data-toggle="tooltip"]').tooltip();
    
    // 初始化弹出框
    $('[data-toggle="popover"]').popover();
    
    // 自动隐藏消息提示
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);
    
    // 表单验证增强
    $('form').on('submit', function(e) {
        var form = $(this);
        if (!form[0].checkValidity()) {
            e.preventDefault();
            e.stopPropagation();
        }
        form.addClass('was-validated');
    });
});

/**
 * Chart.js 默认配置
 */
if (typeof Chart !== 'undefined') {
    Chart.defaults.font.family = "'Microsoft YaHei', 'PingFang SC', 'Helvetica Neue', Arial, sans-serif";
    Chart.defaults.font.size = 14;
    Chart.defaults.color = '#666';
}

/**
 * 创建柱状图
 */
function createBarChart(canvasId, data, options = {}) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return null;
    
    const defaultOptions = {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                display: options.showLegend !== false,
                position: 'top',
            },
            title: {
                display: !!options.title,
                text: options.title || '',
                font: {
                    size: 16,
                    weight: 'bold'
                }
            }
        },
        scales: {
            y: {
                beginAtZero: true,
                ticks: {
                    precision: 0
                }
            }
        }
    };
    
    return new Chart(ctx, {
        type: 'bar',
        data: data,
        options: Object.assign({}, defaultOptions, options)
    });
}

/**
 * 创建饼图
 */
function createPieChart(canvasId, data, options = {}) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return null;
    
    const defaultOptions = {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                position: 'right',
            },
            title: {
                display: !!options.title,
                text: options.title || '',
                font: {
                    size: 16,
                    weight: 'bold'
                }
            }
        }
    };
    
    return new Chart(ctx, {
        type: 'pie',
        data: data,
        options: Object.assign({}, defaultOptions, options)
    });
}

/**
 * 格式化数字（千分位）
 */
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

/**
 * 格式化薪资显示
 */
function formatSalary(min, max) {
    if (min === max) {
        return min + 'K';
    }
    return min + '-' + max + 'K';
}

/**
 * 显示加载动画
 */
function showLoading(containerId) {
    const container = document.getElementById(containerId);
    if (container) {
        container.innerHTML = '<div class="text-center py-5">' +
            '<div class="spinner-border text-primary" role="status">' +
            '<span class="sr-only">加载中...</span>' +
            '</div>' +
            '<p class="mt-3 text-muted">数据加载中，请稍候...</p>' +
            '</div>';
    }
}

/**
 * 确认对话框
 */
function confirmAction(message, callback) {
    if (confirm(message)) {
        callback();
    }
}
