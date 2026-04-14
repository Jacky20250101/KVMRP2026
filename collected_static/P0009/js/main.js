$(function(){
    $.ajax({
        url: "/main/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
                if(i==data.length-1)
					html += "<option selected value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				else
					html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
            }
            $("#sel1").append(html)
        }
    });

    $('#datetimepicker').datetimepicker({
        defaultDate: new Date(),
        format: 'YYYY-MM-DD',
        locale: moment.locale('zh-tw')
    });

    $('#btn1').click(function(){
        $('#produceData').bootstrapTable('refresh')
    })
	


});
//WorkOrder,Cerf,PN,PName,sum(qty) as qty ,sum(PrintWeight) as weight,sum(stockqty) stockqty,sum(stockweight) as stockweight" +
                        //",PackageCode,sum(Pickpics) as Pickpics,sum(Pickback) as Pickback,sum(DeleteWeight) as DeleteWeight//
$('#produceData').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
        {field:'id', title:'No.', align:'left', visible:false, sortable:true},
        {field:'WorkOrder', title:'工單', align:'left', width:'10%', visible:true, sortable:true},
        {field:'Cerf', title:'認證', align:'center', width:'4%', visible:true, sortable:true},
		{field:'PN', title:'料號', align:'left', width:'8%', visible:true, sortable:true},
        {field:'PName', title:'名稱', align:'left', width:'30%', visible:true, sortable:true},
        {field:'PackageCode', title:'單位', align:'center', width:'4%', visible:true, sortable:true},
        {field:'qty', title:'生產件', align:'center', width:'4%', visible:true, sortable:true},
		{field:'weight', title:'重量', align:'right', width:'4%', visible:true, sortable:true,searchable:false},
		{field:'stockqty', title:'入庫件', align:'center', width:'4%', visible:true, sortable:true},
		{field:'backqty', title:'退庫件', align:'center', width:'4%', visible:true, sortable:true},
		{field:'stockweight', title:'重量', align:'right', width:'4%', visible:true, sortable:true,searchable:false},
		{field:'Deleteweight', title:'刪標重', align:'right', width:'4%', visible:true, sortable:true,searchable:false},
		{field:'Pickpics', title:'發料件', align:'center', width:'4%', visible:true, sortable:true},
		{field:'Pickback', title:'發退件', align:'center', width:'4%', visible:true, sortable:true},
		{field:'TTpics', title:'TT件', align:'center', width:'4%', visible:true, sortable:true},
		{field:'TTweight', title:'TT重', align:'right', width:'4%', visible:true, sortable:true,searchable:false},

    ],
    classes:'table',
    //url: "/Produce/P0009/produce/",
	url: "/Produce/P0009/produceQuery/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'id', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    //clickToSelect: false, //是否啟用點擊選中行
    sortable: true, //是否啟用排序
    //singleSelect : false, //设置 true 將禁止多選。
    //exportDataType: 'all',//資料匯出'','all','selected'
    //exportTypes: ['json', 'xml', 'csv', 'txt', 'sql', 'excel'],//輸出格式

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    //toolbar : "#warehoseBtn",//加入按鈕群組
    queryParams: function(params){
        var radioValue;
        var radiogroup = document.getElementsByName('radiogroup');
        for (var i = 0;i<radiogroup.length;i++){
            if(radiogroup[i].type == 'radio' && radiogroup[i].checked)
                radioValue = radiogroup[i].value;
        }
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            date: $('#date').val(),
            en: $('#sel1').val(),
			pn: $('#PN').val(),
			pname: $('#Pname').val(),
			wordorder:  $('#workOrder').val(),
			cerf:  $('#cerf').val(),
        };
        return p;
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 20, //一頁顯示幾筆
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