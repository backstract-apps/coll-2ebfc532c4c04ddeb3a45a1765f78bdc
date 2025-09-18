from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Clients(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None


class ReadClients(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    class Config:
        from_attributes = True


class Providers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None


class ReadProviders(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None


class ReadServices(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_date_time: Optional[Any]=None


class ReadAppointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_date_time: Optional[Any]=None
    class Config:
        from_attributes = True


class ProviderAvailability(BaseModel):
    provider_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None


class ReadProviderAvailability(BaseModel):
    provider_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    class Config:
        from_attributes = True




class PostClients(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsClientId(BaseModel):
    client_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostProviders(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutProvidersProviderId(BaseModel):
    provider_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None

    class Config:
        from_attributes = True



class PutServicesServiceId(BaseModel):
    service_id: Optional[int]=None
    name: Optional[str]=None
    duration_minutes: Optional[int]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_date_time: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsAppointmentId(BaseModel):
    appointment_id: Optional[int]=None
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_date_time: Optional[str]=None

    class Config:
        from_attributes = True



class PostProviderAvailability(BaseModel):
    provider_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True



class PutProviderAvailabilityAvailabilityId(BaseModel):
    availability_id: Optional[int]=None
    provider_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True

