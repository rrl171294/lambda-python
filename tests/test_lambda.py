import json
import pytest
from lambda_function import lambda_handler


def test_lambda_handler_success():
    """Test básico de la función Lambda"""
    event = {
        "key1": "value1",
        "key2": "value2"
    }
    context = None
    
    response = lambda_handler(event, context)
    
    assert response["statusCode"] == 200
    body = json.loads(response["body"])
    assert "message" in body
    assert body["message"] == "¡Lambda ejecutada exitosamente!"


def test_lambda_handler_with_empty_event():
    """Test con evento vacío"""
    event = {}
    context = None
    
    response = lambda_handler(event, context)
    
    assert response["statusCode"] == 200
    body = json.loads(response["body"])
    assert "message" in body


def test_lambda_handler_response_structure():
    """Test de la estructura de respuesta"""
    event = {"test": "data"}
    context = None
    
    response = lambda_handler(event, context)
    
    assert "statusCode" in response
    assert "body" in response
    assert isinstance(response["statusCode"], int)
    assert isinstance(response["body"], str)
    
    # Validar que body es JSON válido
    body = json.loads(response["body"])
    assert isinstance(body, dict)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
