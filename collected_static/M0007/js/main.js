$(function(){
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

    $('#datetimepicker').datetimepicker({
        defaultDate: new Date(),
        format: 'YYYY-MM-DD',
        locale: moment.locale('zh-tw')
    });

    $('#btn1').click(function(){
        $('#produceData').bootstrapTable('refresh')
    })
	
	

});
/*
	$('#produceData').on('blur', '.lotno-input', function () {
    var index = $(this).data('index');
    // 在這裡保存值，例如使用 setValue 函數
    setValue(index);
	});

	$('#produceData').on('click', '.lotno-input', function () {
		var index = $(this).data('index');
		
		// 在這裡處理點擊事件，例如使用 handleLotNoClick 函數
		handleLotNoClick(this, index);
		this.focus()
	});
*/
function setValue(input,index,field) 
{


	var value = $(input).val();
	$('#produceData').bootstrapTable('updateCell', {
			index: index,       //行索引
			field: field,       //列名
			value: value 
	})
    //console.log('rows1', rows);
}
//RefreshData

//changeval
function RefreshData() 
{
	
	var kgArray = ['Kg-165','Kg-170','Kg-175','Kg-180','Kg-185','Kg-190','Kg-195','Kg-200','Kg-205','Kg-210','Kg-215','Kg-220','Kg-225','Kg-230','Kg-235','Kg-240'];
	var i1=1
	var rows = $('#produceData').bootstrapTable('getData');
	var qty=0;
	var carnum=0,num =0
	
	//num = isNaN(parseFloat(input.value)) ? 0 : input.value ;
	
	//alert(document.getElementById(kgArray[4]).value)
	//var colname=kgArray[4]
	kgArray.forEach(function(colname) 
	{
		carnum =document.getElementById(colname).value
		
		num = isNaN(parseFloat(carnum)) ? 0 : carnum ;
		i1=0
		if(num>=0)
		{
			$.each(rows, function (i, row)
			{
				var lot1 = $("#" + i1 + colname).val()
				//alert(lot1)
				qty = lot1 * num
				//eval("var kk1 = row."+colname);
				$("#" + i1 + colname).val(qty);
				
				
				$('#produceData').bootstrapTable('updateCell', {
				index: i1,       //行索引
				field: colname,       //列名
				value: qty        //cell值
				})

				i1 += 1;
			});
		}
	});
	var sumtot=0
	i1 =0
	var cname ="WetSum"
	$.each(rows, function (i, row)
	{
		sumtot=0
		kgArray.forEach(function(colname) 
		{
			sumtot += parseFloat($("#" + i1 + colname).val()) || 0
			
		});
		$("#" + i1 + cname).val(sumtot);
		$('#produceData').bootstrapTable('updateCell', {
				index: i1,       //行索引
				field: cname,       //列名
				value: sumtot        //cell值
				})
				
		i1 += 1;	
		
	});
		
    //console.log('rows1', rows);
}

function changeval(input,colname) 
{
	i1=0
	var rows = $('#produceData').bootstrapTable('getData');
	var qty=0,oldval=0
	num = isNaN(parseFloat(input.value)) ? 0 : input.value ;
	/*
	if(num>0)
	{
		$.each(rows, function (i, row)
		{
			//eval("var kk1 = row["+i1+"]."+colname);
			oldval =$("#" + i1 + colname).val();
			qty = num * oldval
			$("#" + i1 + colname).val(qty);
			$('#produceData').bootstrapTable('updateCell', {
			index: i1,       //行索引
			field: colname,       //列名
			value: qty        //cell值
			})

			i1 += 1;
		});
	}*/
	
    //console.log('rows1', rows);
}

/*
function handleLotNoClick(input, index) 
{
    input.name
	var myArray = ["B", "BC", "BT"];
	var lotNoValue = input.value.trim();
	var rows = $('#produceData').bootstrapTable('getData')
	var imn06Value = rows[index].IMN06;
      nval = rows[index].IMN06.substring(0, 6) ;
	  
	var lot = imn06Value.substring(0,6)
	cerf = imn06Value.substring(6)
    if (lotNoValue == '') 
	{

		input.value = nval ;
		rows[index].LOTNO = nval ;
		$('#produceData').bootstrapTable('updateCell', {
			index: index,       //行索引
			field: input.name,       //列名
			value: nval
		})
	
    }
	
	
}
*/

function SaveData(){
    var sdate = $('#date').val()
	if(confirm(sdate + "資料會被覆蓋!確認?")){
        json = (JSON.stringify($('#produceData').bootstrapTable('getData')));
		var carinfo =(JSON.stringify({"Kg165" : $('#Kg-165').val(),"Kg170" : $('#Kg-170').val(),"Kg175" : $('#Kg-175').val(),"Kg180" : $('#Kg-180').val(),"Kg185" : $('#Kg-185').val(),"Kg190" : $('#Kg-190').val(),"Kg195" : $('#Kg-195').val(),"Kg200" : $('#Kg-200').val(),"Kg205" : $('#Kg-205').val(),"Kg210" : $('#Kg-210').val(),"Kg215" : $('#Kg-215').val(),"Kg220" : $('#Kg-220').val(),"Kg225" : $('#Kg-225').val(),"Kg230" : $('#Kg-230').val(),"Kg235" : $('#Kg-235').val(),"Kg240" : $('#Kg-240').val()}));

		//alert(json)
        $.ajax({
            url: "/Mis/M0007/SaveData/",
            type: 'POST',
            data: {
                date: $('#date').val(),
				en: $('#Beh').val(),
				Cerf: $('#Cerf').val(),
				cardata: carinfo,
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
function download(){
    if(confirm("下載Excel?")){
        json = (JSON.stringify($('#produceData').bootstrapTable('getData')));
		//alert(json)
        $.ajax({
            url: "/Mis/M0007/download/",
            type: 'POST',
            data: {
                date: $('#date').val(),
				en : $('#sel1').val(),
				data : json
            },
            dataType: 'json',
            //async:false,
            success: function(data) 
			{
				alert(data.url)
				var furl = "http://192.168.66.172/UploadFile/" + data.url
				window.location.href = furl; 
			},
			error: function(error) {
				console.error('API call failed:', error);
			},
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			
        });
    }
}

function uonblur(){
    console.log($(this));
}

//WorkOrder,Cerf,PN,PName,sum(qty) as qty ,sum(PrintWeight) as weight,sum(stockqty) stockqty,sum(stockweight) as stockweight" +
                        //",PackageCode,sum(Pickpics) as Pickpics,sum(Pickback) as Pickback,sum(DeleteWeight) as DeleteWeight//
$('#produceData').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
		
        {field:'wType', title:'類別', align:'center', width:'10%', visible:true, sortable:true},
		{field:'WetSum', title:'合計', align:'center', width: 1, visible:true, sortable:false,
		formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "WetSum' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"WetSum\")' value='" + (value === undefined ? '' : value) + "'></input>"
				}},		
		{field:'Kg-165', title:'1.65Kg', align:'center', width: 1, visible:true, sortable:false,
		formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-165' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-165\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-170', title:'1.70Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-170' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-170\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-175', title:'1.75Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-175' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-175\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-180', title:'1.80Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-180' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-180\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-185', title:'1.85Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-185' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-185\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
        {field:'Kg-190', title:'1.90Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-190' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-190\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-195', title:'1.95Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-195' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-195\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-200', title:'2.00Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-200' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-200\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-205', title:'2.05Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-205' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-205\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-210', title:'2.10Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-210' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-210\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-215', title:'2.15Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-215' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-215\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-220', title:'2.20Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-220' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-220\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-225', title:'2.25Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-225' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-225\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-230', title:'2.30Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-230' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-230\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-235', title:'2.35Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-235' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-235\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		{field:'Kg-240', title:'2.40Kg', align:'center', width: 1, visible:true, sortable:false,formatter: function (value, row, index) {
                    return "<input style='width: 80px;' class='lotno-input' id='" + index + "Kg-240' data-index='" + index + "' type='text' onblur='setValue(this," + index + ",\"Kg-240\")' value='" + (value === undefined ? '' : value) + "'></input>"
                }},
		
		{ field: 'index', title: 'SN', align: 'center', width: 1, visible: true, sortable: false,
                formatter: function (value, row, index) {
                    return row.index = index + 1;
                } },
    ],
    classes:'table',
    
	url: "/Mis/M0007/produceQuery/",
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
    queryParams: function(params)
	{
		var p = {
            date: $('#date').val(),
            en: $('#Beh').val(),
			Cerf: $('#Cerf').val()
        };
        return p;
    },
	rowStyle: function (row, index) {
        // Check the value of IMM04 for each row
        if (row.IMM04 == 'Y') {
            // If IMM04 is 'Y', return a style to make the row red
            return { classes: 'bg-info' }; // You can use other classes like 'bg-danger'  'bg-warning' depending on your styling
        }
        // Default styling for other rows
        return {};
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