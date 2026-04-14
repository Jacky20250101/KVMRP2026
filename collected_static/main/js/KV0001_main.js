/*====================django ajax ======*/
jQuery(document).ajaxSend(function(event, xhr, settings) {
    function getCookie(name) {
        var cookieValue = null;
        if (document.cookie && document.cookie != '') {
            var cookies = document.cookie.split(';');
            for (var i = 0; i < cookies.length; i++) {
                var cookie = jQuery.trim(cookies[i]);
                // Does this cookie string begin with the name we want?
                if (cookie.substring(0, name.length + 1) == (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
    function sameOrigin(url) {
        // url could be relative or scheme relative or absolute
        var host = document.location.host; // host + port
        var protocol = document.location.protocol;
        var sr_origin = '//' + host;
        var origin = protocol + sr_origin;
        // Allow absolute or scheme relative URLs to same origin
        return (url == origin || url.slice(0, origin.length + 1) == origin + '/') ||
            (url == sr_origin || url.slice(0, sr_origin.length + 1) == sr_origin + '/') ||
            // or any other URL that isn't scheme relative or absolute i.e relative.
            !(/^(\/\/|http:|https:).*/.test(url));
    }
    function safeMethod(method) {
        return (/^(GET|HEAD|OPTIONS|TRACE)$/.test(method));
    }

    if (!safeMethod(settings.type) && sameOrigin(settings.url)) {
        xhr.setRequestHeader("X-CSRFToken", getCookie('csrftoken'));
    }
});
/*===============================django ajax end===*/

$(function(){
    $('#btn1').click(function(){
        $('#scan').bootstrapTable('refresh')
    })
})

window.operateEvents = {
        'click .addToMyCourse' : function(e, value, row, index) {
            alert(row.ISEQ);
            alert(e);
            alert(value);
            alert(index);
        },
        'click .myCourse' : function(e, value, row, index) {
            $('#scan_data').bootstrapTable('refresh',{
                query:{
                    ISEQ: row.ISEQ
                }});
        }
    }

function operateFormatter(value, row, index) {
        return [
            '<button type="button" class="myCourse btn btn-primary" data-toggle="modal" data-target="#exampleModal">明細</button>'
            ].join('');
    }

$('#scan').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
        {field:'ISEQ', title:'代號', align:'center', width:20, visible:true, sortable:true},
        {field:'DOC_TYPE', title:'單號', align:'center', width:20, visible:true, sortable:true},
        {field:'DOCNO', title:'序號', align:'center', width:20, visible:true, sortable:true},
        {field:'CR_USERNO', title:'使用者', align:'left', width:400, visible:true, sortable:true},
        {field:'CR_DATE', title:'上傳日期', align:'left', width:200, visible:true, sortable:true},
        {field:'operate', title:'操作',align:'center',width:80,events : operateEvents,formatter: operateFormatter}
    ],
    classes:'table',
    url: "/KV0001/Q_ITFILE_D_G/",
    method: 'GET', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    uniqueId:'ISEQ', //哪一個欄位是key
    sortName:'ISEQ', //依照那個欄位排序
    height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : true, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#toolbar",//加入按鈕群組
    queryParams: function(params){
        var p = {

            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            date: $('#date').val(),
            en: $('#sel1').val(),
        };
        return p;
    },

    onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },
    pageSize : 10, //一頁顯示幾筆
    pageList : [ 10, 20, 50, 100], //一頁顯示幾筆的選項

    formatRecordsPerPage:function(pageSize) {
        return '&nbsp;&nbsp;每頁顯示' + pageSize + '筆';
    },
    formatShowingRows:function(fromIndex, toIndex, totalSize) {
        //目前第幾頁
        var currentPage = Math.ceil(fromIndex / this.pageSize);
        //總共幾頁
        var totalPageCount = Math.ceil(totalSize / this.pageSize);
        return '第'+currentPage+'頁&nbsp;&nbsp;共'+totalPageCount+'頁';
    }
});


$(function () {
    //日期設定
    $('#datetimepicker1').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });

    //營運中心
    $.ajax({
        url: "/KV0001/Q_SMfactor/",
        type: 'GET',
        data: {'SM_no':''},
        dataType: 'json',
        success: function(data) {
            var html = "";
            for( var i = 0;i<data.length;i++){
                //console.log(data[i]);
                html += "<option value='"+ data[i].barcode_en +"'>" + data[i].FA_sname + "</option>";
            }
            $("#sel1").append(html);
        }
    });
});


 $('#scan_data').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
        {field:'ISEQ', title:'代號', align:'center', width:20, visible:true, sortable:true},
        {field:'SM_DATE', title:'生產日期', align:'center', width:20, visible:true, sortable:true},
        {field:'PR_NO', title:'料號', align:'center', width:200, visible:true, sortable:true},
        {field:'IMA02', title:'名稱', align:'left', width:300, visible:true, sortable:true},
        {field:'amount', title:'數量', align:'right', width:20, visible:true, sortable:true},
        {field:'weight', title:'重量', align:'right', width:20, visible:true, sortable:true}
    ],
    classes:'table',
    url: "/KV0001/Q_ITFILE_D_S/",
    method: 'GET', //請求方式（*）
    data : {'a':'a'},//所有資料
    dataType : 'json',//服务器返回的数据类型。
    uniqueId:'ISEQ', //哪一個欄位是key
    sortName:'ISEQ', //依照那個欄位排序
    height : 450,
    pagination : true, //使否要分頁
    clickToSelect: false, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : true, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : false, //重新整理
    search : true, //查詢
    //toolbar : "#toolbar",//加入按鈕群組


    onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },
    pageSize : 10, //一頁顯示幾筆
    pageList : [ 10, 20, 50, 100], //一頁顯示幾筆的選項

    formatRecordsPerPage:function(pageSize) {
        return '&nbsp;&nbsp;每頁顯示' + pageSize + '筆';
    },
    formatShowingRows:function(fromIndex, toIndex, totalSize) {
        //目前第幾頁
        var currentPage = Math.ceil(fromIndex / this.pageSize);
        //總共幾頁
        var totalPageCount = Math.ceil(totalSize / this.pageSize);
        return '第'+currentPage+'頁&nbsp;&nbsp;共'+totalPageCount+'頁';
    }
});