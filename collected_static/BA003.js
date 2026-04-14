$(function(){
    //日期設定


   
});

$('#btn1').click(function(){
    $('#tab1-tab').tab('show');
    $('#ProdData').bootstrapTable('refresh')
})
	


$('#tab1-tab').click(function()
{
	$('#tab1-tab').tab('show');
	$('#PickDate').bootstrapTable('refresh')
})

$('#tab2-tab').click(function()
{
	$('#tab2-tab').tab('show');
	
})

function cellStyle(value, row, index) {
    if (value == "Y"){
        return {classes:"text-danger"}
    }
    return{classes:""}
}


$('#ProdData').bootstrapTable({
    columns:[ //欄位設定
        {field:'vendno', title:'廠商編號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'shortname', title:'簡稱', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
		{field:'connectman', title:'連絡人', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'movetel', title:'行動', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'offtel1', title:'電話', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'fax', title:'傳真', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'serno', title:'統編', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'daynum', title:'結帳日', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'taxdesc', title:'稅率', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'stoped', title:'狀態', align:'left', width:8, widthUnit:'%', visible:true, sortable:true},

    ],
    classes:'table',
    url: "/BA/BA003/PROD/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#warehoseBtn",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
        };
        return p;
    },
    onDblClickRow: function (row) {
            // 當點擊大類表格某行時，調用載入中類的方法
            PickMin(row.vendno);
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 20, //一頁顯示幾筆
    pageList : [ 10, 20, 30, 50], //一頁顯示幾筆的選項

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

function PickMin(vendno)
{
	$('#tab2-tab').tab('show');
	$('#mode').val('1');
	$('#vendno').val(vendno);
    $('#vendno').prop('readonly', true);

	$.ajax({
		url: '/BA/BA003/PRODDOCU/', // 替換為實際 API 路徑
		type: 'POST',
		data: { partno: vendno },
		success: function (data) {
			if(data){
				$("input[name='w']").each(function () 
				{
					let id = $(this).attr("id");
					if (data[id] !== undefined) 
					{
						$(this).val(data[id]);
					}
				})
				$("#taxdesc").val(data.taxdesc)
				
			}
				
		}
	});
}

function Additem()
{
	$('#tab2-tab').tab('show');
	var colinfo = ["mode", "stoped","compid"];
	$('#mode').val('0');
	$('#vendno').prop('readonly', false);
	$("#stoped").prop("checked", false);
	$("input[name='w']").each(function () {
    let id = $(this).attr("id");

		if (colinfo.includes(id)) {
			return; // 跳過在 colinfo 裡的 input
    }
    $(this).val(''); // 清空 input 值
	});
	
}

function setValue(input,index,field,TName) 
{
	var value = $(input).val();
	var val2=""
	if (TName =="PickMin")
	{
		var rows = $('#PickMin').bootstrapTable('getData')
		val2 = rows[index].MSTATUS;
		if(val2 !="N")
		{
			$('#'+TName).bootstrapTable('updateCell', {
				index: index,       //行索引
				field: "MSTATUS",       //列名
				value: "U" 
			})
		}
	}
	else if(TName =="PickDetail")
	{
		//val2 = $('#'+index+'STATUS').val();
		var rows = $('#PickDetail').bootstrapTable('getData')
		val2 = rows[index].STATUS ;
		if(val2 !="N")
		{
			$('#'+TName).bootstrapTable('updateCell', {
				index: index,       //行索引
				field: "STATUS",       //列名
				value: "U" 
			})
		}
	}
	
	$('#'+TName).bootstrapTable('updateCell', {
			index: index,       //行索引
			field: field,       //列名
			value: value 
	})
	
    //console.log('rows1', rows);
}

function Saveit() 
{
	var colinfo = ["stoped"];
	var intcol = ["daynum","salerate"];
	if(confirm( " 確認存檔?"))
	{
		let data = {};
		$("input[name='w']").each(function () 
		{
			let id = $(this).attr("id");   // 用 id 當 key
			let val = $(this).val();       // 取值
			if (intcol.includes(id)) {
				data[id] = val ? parseFloat(val) : 0;
			} else {
				data[id] = val;  // 保持字串
			}
		});
		//alert(json)
        $.ajax({
            url: "/BA/BA003/Saveit/",
            type: 'POST',
            headers: {'X-CSRFToken': getCookie('csrftoken')},
            data: JSON.stringify({
                vendno : $('#vendno').val(),
				columns : "vendno",
				tablename : "aacvend",
				mode : $('#mode').val(),
                datas : data
            }),
			contentType: "application/json; charset=utf-8",
            dataType: 'json',
            //async:false,
            success: function(data) {

                alert('已更新!');
            },
			complete : uonblur()
        });
    }
	
}
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            // Does this cookie string begin with the name we want?
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

function Save3() 
{
	if(confirm( " 確認存檔?")){
        json = (JSON.stringify($('#PickDetail').bootstrapTable('getData')));
		//alert(json)
        $.ajax({
            url: "/AC/A0003/aacrptzci/",
            type: 'POST',
            data: {
                tbid: $('#TBID').val(),
				seqno: $('#seqno').val(),
                data : json
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                //unWait()
                //$('#scan').bootstrapTable('refresh');
                alert('處理成功');
            },
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			complete : uonblur()
        });
    }

}
parts=[ 
        {field:'parttype', title:'類別代碼', align:'center', width:25, visible:true, sortable:true},
        {field:'typedesc', title:'名稱', align:'center', width:80, visible:true, sortable:true},        
    ]

unit=[ 
        {field:'parttype', title:'單位代碼', align:'center', width:25, visible:true, sortable:true},
        {field:'typedesc', title:'名稱', align:'center', width:80, visible:true, sortable:true},        
    ]

function selparttype(stype) 
{
    var defaultCol=parts
	if (stype==='unit')
		defaultCol=unit
	$('#exampleModal').modal('show');
	$('#seltype').val(stype)
	$('#part_data').bootstrapTable('refreshOptions', {
			columns: defaultCol, // 使用 btn1 的列配置
        });
		
	}

function taxtype() 
{
	$('#exampleModal1').modal('show');

	$('#tax_data').bootstrapTable('refresh')
		
	}

	
$('#part_data').bootstrapTable({
    columns:[],
    classes:'table',
    url: "/BA/BA002/parttype/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'parttype', //哪一個欄位是key
    sortName:'parttype', //依照那個欄位排序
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
            seltype: $('#seltype').val(),
        };
        return p;
    },
    onDblClickRow: function (row) {
		if(row)
		{
			
			if ($('#seltype').val()==="unit")
			{
				$("#unit").val(row.parttype);
				$("#unitdesc").val(row.typedesc);
			}
			else
			{
				$("#parttype").val(row.parttype);
				$("#typedesc").val(row.typedesc);
			}
			$('#exampleModal').modal('hide');
		}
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

$('#tax_data').bootstrapTable({
    columns:[ 
        {field:'taxtype', title:'稅率代碼', align:'center', width:25, visible:true, sortable:true},
        {field:'taxdesc', title:'名稱', align:'center', width:80, visible:true, sortable:true},        
    ],
    classes:'table',
    url: "/BA/BA002/taxtype/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'parttype', //哪一個欄位是key
    sortName:'parttype', //依照那個欄位排序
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
            seltype: $('#seltype').val(),
        };
        return p;
    },
    onDblClickRow: function (row) {
		if(row)
		{
			

			
				$("#taxtype").val(row.taxtype);
				$("#taxdesc").val(row.taxdesc);
			
			$('#exampleModal1').modal('hide');
		}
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




function PickShow() {
    $('#exampleModal').modal('show'); // 显示模态框
    $('#ACNOData').bootstrapTable('refresh'); // 刷新表格
}


function uonblur(){
    console.log($(this));
}



