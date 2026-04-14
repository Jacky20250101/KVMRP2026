/*====================django ajax ======*/
document.write('<script src="/static/main/js/csrftoken.js"></script>');
/*===============================django ajax end===*/

//全域設定
$(function(){
    $('#btn1').click(function(){
        $('#workOrder_bom').bootstrapTable('refresh')


    });

    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw'),
    });

    $.ajax({
        url: "/main/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
                if(i==0)
					html += "<option selected value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				else
					html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				
            }
            $("#sel1").append(html)
        }
    });

    $('#workOrderbtn').click(function(){
        $('#workOrder_data').bootstrapTable('refresh');
    })
    $('#sel1,#dateform,#workOrderbtn,#date,#workOrder').click(function(){
        $('#workOrder_bom').bootstrapTable('removeAll');
    })
    $('#sel1,#dateform,#date').click(function(){
        $('#workOrder').attr("value","");
        $('#workOrderBom').attr("value","");
    })
});

function saveWorkOrder(){
    var str = $("#workOrder_data").find("tr:not(:first).selected").map(function(i,e){
            return $(e).children("td:not(:first):not(:last)").map(function(j,el){
                return  $(el).html();
            }).get().join(",");
        }).get();
    var array = str[0].split(",");
    $("#workOrder").attr("value",array[0]);
    $("#workOrderBom").attr("value",array[1]);
    //console.log(array);
};

$('#workOrder_data').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
        {field:'SFB01', title:'工單編號', align:'center', width:50, visible:true, sortable:true},
        {field:'SFB05', title:'產品編號', align:'center', width:20, visible:true, sortable:true},
        {field:'IMA02', title:'產品名稱', align:'center', width:100, visible:true, sortable:true},
        {field:'GEM02', title:'工作組別', align:'center', width:20, visible:true, sortable:true},
    ],
    classes:'table',
    url: "/KV0002/Q_workOrder/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'SFB01', //哪一個欄位是key
    sortName:'SFB01', //依照那個欄位排序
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
    rowStyle:function(row,index){
        if (row.STATUS == "確認")
            return { classes:"success"}
        else
            return {}
    },
	onDblClickRow: function (row, $element) {
        // 在這裡處理行雙擊事件，row是雙擊的行的數據，$element是雙擊的行的jQuery對象
        // 例如，您可以獲取行數據的某個字段值
        $("#workOrder").attr("value",row.SFB01);
		$("#workOrderBom").attr("value",row.SFB05);
		$('#exampleModal').modal('hide');
		if(row.SFB01 !="")
		{
			$('#workOrder_bom').bootstrapTable('refresh')
		}
        //console.log('Double clicked row with work order number: ' + workOrderNumber);
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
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

$(".ss1").change(function() {
  var indexSelected = $(this).parent().parent()[0].rowIndex - 1;
  var valueSelected = $(this).children('option:selected').val();
  $('#workOrder_bom').bootstrapTable('updateCell', {
    index: indexSelected,
    field: 'name',
    value: valueSelected
  })
});

$('#workOrder_Certification').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
        {field:'id', title:'代號', align:'center', width:20, visible:false, sortable:true},
        {field:'name', title:'名稱', align:'left', width:20, visible:true}
    ],
    classes:'table',
    method: 'POST', //請求方式（*）
    data : getRandomData(),//所有資料
    uniqueId:'id', //哪一個欄位是key
    sortName:'name', //依照那個欄位排序
    //height : 105,
    pagination : false, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : false, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : false, //分頁/不分頁切換
    showRefresh : false, //重新整理
    search : false, //查詢

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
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

function getRandomData() {
  var data = [];
    data.push({
      id: "0",
      name: 'CAS'
    });
    data.push({
      id: "1",
      name: 'TAP'
    });
  return data;
}

$(function(){
    $('#workOrder_bom').bootstrapTable({
        columns:[ //欄位設定
            {field:'BMM03',class:'BMM03', title:'料件編號', align:'left', width:10, visible:true, sortable:true},
            {field:'IMA02', title:'料件名稱', align:'left', width:200, visible:true, sortable:true},
            {field:'EN', title:'批號', align:'left', width:10, visible:true, sortable:true,cellStyle:{classes:"edit"}},
            {field:'IMA25', title:'單位', align:'left', width:10, visible:true, sortable:true},
            {field:'AMOUNT', title:'數量', align:'right', width:10, visible:true, sortable:true,footerFormatter:getweight,cellStyle:{classes:"edit"}}
        ],
        classes:'table',
        url: "/KV0002/Q_BOM/",
        method: 'POST', //請求方式（*）
        data : [],//所有資料
        dataType : 'json',//服务器返回的数据类型。
        contentType:"application/x-www-form-urlencoded", //傳送格式設定
        uniqueId:'BMM03', //哪一個欄位是key
        sortName:'BMM03', //依照那個欄位排序
        height : 450,
        pagination : false, //使否要分頁
        clickToSelect: false, //是否啟用點擊選中行
        striped: true, //是否顯示行間隔色
        sortable: true, //是否啟用排序
        singleSelect : true, //设置 true 將禁止多選。
        showFooter: true,//显示隐藏底部

        //可於ToolBar上顯示的按鈕
        showColumns : true, //顯示/隱藏哪些欄位
        showToggle : false, //名片式/table式切換
        showPaginationSwitch : true, //分頁/不分頁切換
        showRefresh : true, //重新整理
        search : true, //查詢
        toolbar : "#toolbar",//加入按鈕群組
        queryParams: function(params){
            var check1 = document.getElementById("check1");
            //console.log(check1.checked);
            var p = {
                //查询框中的参数传递给后台
                // 请求时向服务端传递的参数
                date: $('#date').val(),
                en: $('#sel1').val(),
				sfb01:$('#workOrder').val(),
                workOrderBom: $('#workOrderBom').val(),
                Certification: outBound('workOrder_Certification'),
                defdata: check1.checked,
            };
            return p;
        },
		
        onClickCell: function(field, value, row,$element){
            //$element.attr('contenteditable', true);
			let index = $element.parent().data('index');
			var mmg = document.getElementById("msg");
			mmg.value = '行:' + (index+1)  
				
            $element.blur(function(){
                index = $element.parent().data('index');
                let tdValue = $element.html();
				tdValue = tdValue.replace('<br>', '');
                if(field == "AMOUNT"){
                    tdValue = isNaN(parseFloat(tdValue)) ? 0 : tdValue ;
                    if(row['IMA25'] != 'KG'){
                        tdValue = isIntegre(parseFloat(tdValue)) ? tdValue : 0 ;
                    }
                }
				
				if(field=="AMOUNT")
					mmg.value = '行:' + (index+1) + ' 數量:' + tdValue 
				else
					mmg.value = '行:' + (index+1) + ' 批號:' + tdValue 
				saveData(index, field, tdValue);
				
            })
        },
        onPostBody: function(){
            //body處理完後執行
            $('.edit').attr('contenteditable', true);//.attr('onblur','uonblur()').attr('onfocus','uonfocus(this)');
        },

        /*onPageChange:function(currentPage, pageSize) {
            console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
        },*/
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
})

function getweight(data) {

    var sum = 0;
    for (var i=0;i<data.length;i++) {
        sum += parseFloat(data[i].AMOUNT);
    }
    return sum.toFixed(2)
};

function saveData(index, field, value) {
    $('#workOrder_bom').bootstrapTable('updateCell', {
        index: index,       //行索引
        field: field,       //列名
        value: value        //cell值
    })
}

function outBound(id) {
    //表頭
    var a =new Array();
    $("#" + id).find("th:not(:first)").each(function(index,item){
        a.push($(this).attr("data-field"));
    });
    //console.log(a);
    //遍歷選取的，tr、td...拼裝json
    var str = "[" + $("#" + id).find("tr:not(:first).selected").map(function(i,e){
        return "{" + $(e).children("td:not(:first)").map(function(j,el){
            return '"' + a[j] + '":"' + $(el).html() + '"';
        }).get().join(",") + "}";
    }).get().join(",") + "]";
    return str;
}

function enterWarehouse(){
    if(confirm("入庫確認?")){
        json = (JSON.stringify($('#workOrder_bom').bootstrapTable('getData')));
        $.ajax({
            url: "/KV0002/I_sfu/",
            type: 'POST',
            data: {
                workOrder : $('#workOrder').val(),
                en : $('#sel1').val(),
                data : json
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                
                
                alert('入庫單號:' + data.wtcode);
            },
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			complete : uonblur()
        });
    }
}

function Wait() {
    $('#loadingWait').modal('show');
}

function unWait() {
    $('#loadingWait').modal('hide');
    window.location.reload();
}

function uonblur(){
    console.log($(this));
}

function uonfocus(data){
    console.log(data);
}

function isIntegre(obj){
    return obj%1 === 0
}