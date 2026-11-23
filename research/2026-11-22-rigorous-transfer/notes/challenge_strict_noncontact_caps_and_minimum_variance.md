# Strict noncontact caps and minimum-variance decoding resets

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **SNC35-challenge**.
Status: **written exact extension; independent audit requested**.

This strengthens the smooth-cap construction in SCE35,
`challenge_smooth_contact_embedding_of_two_dimensional_decoder.md`,
exact `97f0597103c6fe766f2757bd6a01f643a15a941e`.
It removes the possible objection that the coding resets in that version
were gratuitous nontrivial decompositions of senders already on a flat
contact face. A small downward bump makes every open rounding gap a
strict noncontact region. The same band-endpoint reset is then an
optimal contact representation, and every optimal representation has
the same total velocity variance.

The application remains a two-dimensional auxiliary countertest. It
does not satisfy the original global native source hypothesis or the
normalized global sharp-modulus/barrier input. It is not a counterexample
to the target or to a theorem using those stronger hypotheses.

## 1. Modify the cap without changing its convex envelope

Keep SCE's r-periodic smooth psi, with

    psi''=-1+r sum_k mollifier_eta(s-kr)>=-1.

For this extension choose the standard even mollifier strictly positive
throughout (-eta,eta), for example the normalized rescaling of
exp[-1/(1-s^2)] on (-1,1), extended by zero. This is one of SCE's allowed
mollifiers and makes H^B strictly convex inside each contact band.

Let phi be a fixed smooth function positive on (0,1), zero outside that
interval, and flat to every order at 0 and 1; normalize 0<=phi<=1.
On every gap (kr+eta,(k+1)r-eta) set

    phi_gap(s)=phi((s-kr-eta)/(r-2eta)),

and set it to zero on the intervening contact bands. This is a smooth
r-periodic function. As eta<r/4, its first two derivatives are bounded
by C/r and C/r^2 respectively, with constants independent of eta.

Fix any small positive constant b, for example b=1/100, and replace psi by

    psi_tilde=psi+b r^2 phi_gap.                     (N1)

At a mesh time the old smooth convex cap height is

    H^B(v)=q|v|^2/2-B(v).

The modified field B_tilde=1-q sum_m psi_tilde(s_m) satisfies

    q|v|^2/2-B_tilde(v)
        =H^B(v)+b q r^2 sum_m phi_gap(s_m)>=H^B(v). (N2)

The added term is zero on the contact bands and strictly positive on
each open gap. On every product cell the previous band-endpoint law
has the sender barycentre and is supported where equality holds in N2.
H^B is affine on that face. Therefore its expected modified height is
exactly H^B(v). The lower bound in N2 and this explicit upper bound give

    convex_envelope(q|.|^2/2-B_tilde)=H^B globally.  (N3)

In particular, a sender with at least one gap coordinate is now strictly
above its convex envelope. A sender with every coordinate in a contact
band remains a point contact, where the minimum-variance choice is the
identity.

Use B_tilde_i in SCE's time extension and complementary-field formula,

    G0=(c_prod/B_tilde_1)^(1-chi) B_tilde_0^chi,
    G1=c_prod/G0.

The bounds G_i<=B_tilde_i and own-plateau equality are unchanged. At a
guarded sender all prospective band receivers are still in the own
plateau. Thus the same global lower support proves that its original
G_i convex envelope equals H_i^B at the sender, and the explicit receiver
law is a genuine optimal contact representation. Its exact contact gap is

    W_i=b q r^2 sum_m phi_gap(s_m),
    E[G_i(after)-G_i(before)]
                    =W_i+(q/2)E|Delta V|^2.          (N4)

There is no identity loophole at a strict noncontact sender.

## 2. Why the displayed contact law has minimum variance

Take any probability law pi with barycentre v that attains the original
G_i contact representation at a guarded sender. Its expected height is
H_i^B(v). Since the original height is at least H_i^B everywhere, Jensen
gives a chain of equalities:

    E_pi[h_i] >= E_pi[H_i^B] >= H_i^B(v),

with equality in both. Consequently pi is supported where h_i=H_i^B,
and on the affine support face of H_i^B through v. For a gap coordinate
that face spans the corresponding closed shrunken interval, but the
strict bump in N2 excludes its interior from the equality set. Only
its two endpoints remain. A coordinate in the interior of a contact
band is fixed, since H_i^B is strictly convex there. Boundary coordinates
are treated by the same limiting face statement.

Thus every attaining contact representation is supported on the same
Cartesian face vertices as the explicit band-rounding law. In one gap
coordinate with endpoints a<b, its barycentre fixes the two marginal
probabilities and hence fixes the variance:

    E(u_m-v_m)^2=(v_m-a)(b-v_m).

Summing coordinates proves that every such representation has the same
total Euclidean velocity variance. The independent-coordinate corner
law used in SCE is therefore a minimum-variance optimal contact law.
Possible differences in the correlation of the coordinate choices do
not change that variance. In one velocity dimension the endpoint law
is unique, exactly the canonical balayage for this smooth noncontact
gap. The decoder countertest itself still uses d=2.

This argument does not assert a general multidimensional least element
in convex order. Its precise claim is the equality of total quadratic
cost for the contact representations of these particular faces.

## 3. Every previous resource estimate survives

The modified cap still has amplitude O(qr^2), velocity Lipschitz norm
O(qr), and the same integrated material bound O(qr^2(l+N)). The smooth
bump's derivatives have no negative power of eta. For sigma<1, SCE's
full-tail Lipschitz calculation therefore still gives

    P_(B_tilde)+N_(B_tilde)<=C q r^(2-sigma),
    Gamma(B_tilde)<=C q^2 r^(4-sigma).

Receiver locations and the band-rounding probabilities have not changed.
The exact index coupling and the robust decoder probability estimates
are consequently identical. The original fields remain globally
dominated by their own caps and equal to them at every live source.
The full receiving loss D_i and SCE's curvature/energy comparison still
apply.

The normalized stopped identity SCE S18 now has the extra favorable
contact-gap term E sum W_i/q on its right when solving for the receiving
loss. By N4 this is at most C N r^2, already included in R_N. No other
term changes its order. Thus all the weighted full curvature, material,
birth and jump-energy estimates, reset-feature squares, own-height
moments, and spatial separation remain valid with different fixed
constants, subject to the same SCE decoder/true-exit construction.

In particular, restricting a proposed generic communication theorem to
minimum-variance contact representations does not by itself remove this
auxiliary construction. A particular additional selector property or a
stronger use of the original global PDE/sharp modulus would still have
to be identified and proved.
