$(function(){
    //日期設定
    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });

    $.ajax({
        url: "/main/getunit/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
                html += "<option value='" + data[i].unitno + "'>" + data[i].unitdesc + "</option>";
            }
            $("#unit").append(html)
        }
    });

    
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


function cellStyle(value, row, index) {
    if (value == "Y"){
        return {classes:"text-danger"}
    }
    return{classes:""}
}

//compid	pers_no	firstname	lastname	pid	dept_no	group_no	gztp_no	zhiwu_no	shengshi_no	mz_no	in_date	tran_date	out_date	sex_no	martp_no	birthday	height	weight	bloodtype	jgaddress	conaddress1	conaddress2	contel	emecontact	emerelation	emetel	docu_id	remarks	bank_no	createby	createdt	lasteditby	lasteditdt	fcarddate	wktp_no	kqclass	xl_no	roomno	movetel	actype	xjdays	picname	picfile	picname2	picname3	picname4	picname5	picname1	picfile2	picfile3	picfile4	picfile5	picfile1	passportno	passportedt	fypers	wkcard	tbdate	jbbe	lbbe	ltbe	ttbdate	leftxjtime	gzclasso	zitirate	evemovetel	lbbdate	ltbdate	lbtbdate	lttbdate	CARDNO	privilege	pcompno	caktype	ifserok	brej	bok	brec	crej	cok	crec	drej	dok	drec	erej	eok	erec	dook	yuliu1	yuliu2	yuliu3	yuliu4	yuliu5	yuliu6	yuliu7	yuliu8	yuliu9	yuliu10	yuliu11	yuliu12	tjrpers_no	tjrpers_name	picture1
$('#ProdData').bootstrapTable({
    columns:[ //欄位設定
        {field:'pers_no', title:'工號', align:'left', width:'10%', visible:true, sortable:true},
        {field:'lastname', title:'姓名', align:'left', width:'10%', visible:true, sortable:true},
		{field:'pid', title:'身分證', align:'left', width:'10%', visible:true, sortable:true},
		{field:'dept_no', title:'部門id', align:'left', width:'10%', visible:false, sortable:true},
		{field:'c_desc', title:'部門', align:'left', width:'8%', visible:true, sortable:true},
		{field:'in_date', title:'到職日', align:'left', width:'10%', visible:true, sortable:true},
		{field:'birthday', title:'出生日期', align:'left', width:'10%', visible:true, sortable:true},
		{field:'conaddress1', title:'地址', align:'left', width:'15%', visible:true, sortable:true},
		{field:'out_date', title:'離職日', align:'left', width:'5%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/HR/H0002/PROD/",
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
            PickMin(row);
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

function PickMin(row)
{
	$('#tab2-tab').tab('show');
	$('#mode').val('1');
	var colinfo = ["pers_no","b.c_desc","lastname","c_desc","in_date","birthday","conaddress1","dept_no"];
	$('#mode').val('1');
	colinfo.forEach(function(col) 
	{
		$('#'+col).val(row[col]) 
	});
      
}

function Additem()
{
	$('#tab2-tab').tab('show');
	var colinfo = ["mode","compid"];
	$('#mode').val('0');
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
	//var colinfo = [compid,parttype,typedesc];
	var intcol = [""];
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
            url: "/API/Savecommon/",
            type: 'POST',
            data: JSON.stringify({
                datas : data,
				//unitdesc : $('#unitdesc').val(),
				pkkey : "compid,pers_no",
				columns : "compid,pers_no,lastname,in_date,birthday,conaddress1,dept_no,pid",
				tablename : "apepersdocu",
				mode : $('#mode').val(),
            }),
			contentType: "application/json; charset=utf-8",
            dataType: 'json',
            //async:false,
            success: function(data) {

                alert(data.resp);
            },
			complete : uonblur()
        });
    }
}

function Save3() 
{
	if(confirm( " 確認存檔?")){
        json = (JSON.stringify($('#PickDetail').bootstrapTable('getData')));
		//alert(json)
        $.ajax({
            url: "/HR/H0002/aacrptzci/",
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


function selparttype(stype) 
{

	$('#exampleModal').modal('show');
	$('#seltype').val(stype)
	$('#depts').bootstrapTable('refresh')
		
}


	
$('#depts').bootstrapTable({
    columns:[{field:'parttype', title:'部門代碼', align:'center', width:25, visible:true, sortable:true},
        {field:'typedesc', title:'名稱', align:'center', width:80, visible:true, sortable:true},        ],
    classes:'table',
    url: "/HR/H0002/depts/",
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
			
			$("#dept_no").val(row.parttype);
			$("#c_desc").val(row.typedesc);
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







function uonblur(){
    console.log($(this));
}



