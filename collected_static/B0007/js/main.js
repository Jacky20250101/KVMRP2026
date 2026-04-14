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
	$.ajax({
        url: "/workno/",
        type: "POST",
        data: {"date" :$('#date').val(),"workno": $('#workno').val()},
        dataType: "json",
        success: function(data)
		{
            //alert(data[0].SFB05)
			
			var html = "";
            for(var i = 0;i < data.length;i++){
                if(i==data.length-1)
					html += "<option selected value='" + data[i].SFB01 + "'>" + data[i].SFB01 + "</option>";
				else
					html += "<option value='" + data[i].SFB01 + "'>" + data[i].SFB01 + "</option>";
            }
            $("#workno").append(html)
        }
    });

});
function setValue(index,field,val) 
{
	$('#produceData').bootstrapTable('updateCell', {
			index: index,       //行索引
			field: field,       //列名
			value: val 
	})
    //console.log('rows1', rows);
}

function Writeit() 
{
	
	var rows = $('#produceData').bootstrapTable('getData');
	var wkno =""
	if ($('#workno option').length >= 1)
		wkno = $('#workno option').eq(1).val();
	else 
		return false;
	$.each(rows, function (i, row)
	{
		var i1 =0
		if( row.TRUCKNO !="" && row.WORKORDER=="")
		{
		
			$('#produceData').bootstrapTable('updateCell', {
			index: i1,       //行索引
			field: "WORKORDER",       //列名
			value: wkno        //cell值
			})
			row.WORKORDER = wkno
		}
		i1 += 1;
	});
		
	
	

}


$('#produceData').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
        {field:'SLAUNO', title:'序號', align:'left', width:'5%', visible:true, sortable:true},
        {field:'TRUCKNO', title:'車牌', align:'left', width:'8%', visible:true, sortable:true},
        {field:'STR_PRDTIME', title:'開始', align:'center', width:'5%', visible:true, sortable:true},
        {field:'END_PRDTIME', title:'結束', align:'center', width:'5%', visible:true, sortable:true},
        {field:'FARMWET', title:'農場磅重', align:'right', width:'5%', visible:true, sortable:true,searchable:false},
        {field:'FARMQTY', title:'農場羽', align:'right', width:'5%', visible:true, sortable:true},
        {field:'PRDQTY', title:'屠宰羽', align:'right', width:'5%', visible:true, sortable:true},
		{field:'PRDWET', title:'屠宰重', align:'right', width:'5%', visible:true, sortable:true},
        {field:'DEADQTY', title:'死雞羽', align:'right', width:'5%', visible:true, sortable:true},
        {field:'DEADWET', title:'死雞重', align:'right', width:'5%', visible:true, sortable:true},
        {field:'AVGWET', title:'平均重', align:'right', width:'5%', visible:false, sortable:true},
		{field:'PRE_AVGWET', title:'農場均重', align:'right', width:'5%', visible:true, sortable:true},
        {field:'WORKORDER', title:'委外工單', align:'left', width:'15%', visible:false, sortable:true,formatter: function (value, row, index) {
                    return "<input style='width: 130px;' class='lotno-input' id='" + index + "WORKORDER' data-index='" + index + "' type='text' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
    ],
    classes:'table',
    url: "/Purchase/B0007/produceCode/",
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
    toolbar : "#btnGroup",//加入按鈕群組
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
        };
        return p;
    },
	onClickRow: function (row, $element, field)
        {
			var wval = ""
			var cIndex = $element.index();
			var worknoOptions = $('#workno option');
			
			if(row.WORKORDER == "") 
			{
                    // If worknum is empty, set the first option value to worknum value
                    row.WORKORDER = worknoOptions.eq(1).val();
					wval = row.WORKORDER
            }else
			{
				var j=0
				for (var i = 0; i < worknoOptions.length; i++) 
				{
					j=i
					if (worknoOptions.eq(j).val() == row.WORKORDER) 
					{
						// Set the next option value to worknum value
						if ((j+1)  ==worknoOptions.length)
							j=1
						else
							j+=1
						
						row.WORKORDER = worknoOptions.eq(j).val();
						wval = row.WORKORDER
						
						break;
					}
				}
				
			}
			if(wval>"")
				setValue(cIndex,"WORKORDER",wval)
		
        },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 50, //一頁顯示幾筆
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

function QuoteExcel(){
    if(confirm("下載Excel?"))
	{
        $.ajax({
            url: "/Purchase/B0007/download/",
            type: 'POST',
            data: {
                date: $('#date').val(),
            },
            dataType: 'json',
            //async:false,
            success: function(data) 
			{
				if (data.url && data.url.trim() !== "") { 
				
				var furl = "http://192.168.37.3/UploadFile/" + data.url;
				window.location.href = furl; 
				}else
				{
						alert("無資料!");
				}
	
				
			},
			error: function(error) {
				console.error('API call failed:', error);
			},
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			
        });
    }
}
function Saveit()
{
	if(confirm("儲存確認?")){
        json = (JSON.stringify($('#produceData').bootstrapTable('getData')));
        $.ajax({
            url: "/Purchase/B0007/Saveit/",
            type: 'POST',
            data: {
                date: $('#date').val(),
                data : json
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                alert('處理成功');
            },
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			complete : uonblur()
        });
    }
}
function uonblur(){
    console.log($(this));
}