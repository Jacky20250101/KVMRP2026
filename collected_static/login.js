/*====================django ajax ======*/
document.write('<script src="/static/main/js/csrftoken.js"></script>');
/*===============================django ajax end===*/
//compid,compname
$(function(){
    $.ajax({
        url: "/main/comp/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
                //html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				if(i==0)
					html += "<option selected value='" + data[i].compid + "'>" + data[i].compname + "</option>";
				else
					html += "<option value='" + data[i].compid + "'>" + data[i].compname + "</option>";
            }
            $("#comp").append(html)
        }
    });


});

