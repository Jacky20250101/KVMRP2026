function isEmptyObject(obj) {
    'use strict';
    for (var key in obj) {
        return true;
    }
    return false;
}
$(function() {
    $('[data-submenu]').submenupicker();
  });