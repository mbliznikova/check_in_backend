"""Tests for invitation endpoints."""
import json

from django.test import override_settings
from django.urls import reverse

from ..models import Invitation
from .test_utils import BaseTestCase


class CreateInvitationTestCase(BaseTestCase):

    @override_settings(INVITE_BASE_URL="https://app.example.com")
    def test_invite_link_uses_invite_base_url(self):
        response = self.client.post(
            reverse("create_invitation"),
            json.dumps({"email": "new@example.com", "role": "teacher"}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 201)
        invitation = Invitation.objects.get(email="new@example.com")
        self.assertEqual(
            json.loads(response.content)["inviteLink"],
            f"https://app.example.com/invite/{invitation.id}",
        )
