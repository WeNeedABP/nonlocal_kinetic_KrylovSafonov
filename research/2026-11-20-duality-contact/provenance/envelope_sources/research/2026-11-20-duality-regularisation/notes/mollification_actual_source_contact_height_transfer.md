# ACH34 — Actual source height transfers to genuine phase contacts

**20 November 2026. Material final refinement proposed by `/root`,
proved here; independent review requested.** This is an actual
source-to-contact resource. It is not a contact-volume, normal-image,
receiving-law or communication theorem.

Input: JPE34 exact **26fa2b1055d94d51794700d700c45b106509166f**,
with individual-contact delta audit
**fc83cc7a1d32353f66bf31951db5cf151db4c896**. The older JPF smooth
face identity and full-tail collision comparison are identified in JPE.
Native majority cohorts and their ORIGINAL bounded-row prefixes have
the own-height resource used below by NMP34 exact
**75902ae8b2e1f86589aef94864a9748420ce5ddd**. No resource is
transferred to a changed dynamics in this note.

## 1. Exact contact-deficit identity

Let 0<=f<=M globally, q(z)=z^T Q z/2 with Q positive definite,
Gamma=conv(q-f), and U=q-Gamma. For an attained active contact
representation z=sum theta_i z_i, sum theta_i=1, one has EXACTLY

    M-U(z)=sum theta_i[M-f(z_i)]
               +(1/2)sum theta_i|Q^(1/2)(z_i-z)|^2. (C1)

Indeed Gamma(z)=sum theta_i[q(z_i)-f(z_i)] and the difference
sum theta_i q(z_i)-q(z) is the displayed quadratic variance.
Both terms on the right are nonnegative; U>=f and 0<=U<=M.

Fix any Borel attained contact kernel kappa_z=sum theta_i delta_(z_i).
The estimates apply to every such choice. For continuous bounded f,
the quadratic coercivity gives compact contact sets on compact sender
sets by JPE J5; an attained measurable choice may therefore be made
from the closed finite-contact representation multifunction. One may
alternatively retain a specified Borel active representation as an
explicit premise, without claiming any nonsmooth face derivative.

## 2. Keep the actual source carrier

Let mu(dt,dz) be the actual finite cohort/occupation measure and let
F>=0 be its own literal full height. Put

    G=exp(-alpha F/2),    f=G,    M=1.

Assume int F dmu<=C_H and bounded total mass. Then

    int(1-G)dmu<=alpha C_H/2.

Push each actual sender to its genuine contacts using kappa_z,
retaining the coupling pi(dt,dz,dz')=mu(dt,dz)kappa_(t,z)(dz').
C1 and 1-U<=1-G give

    int(1-G(t,z'))dpi<=alpha C_H/2,
    int|Q_t^(1/2)(z'-z)|^2 dpi<=alpha C_H.         (C2)

This is a source-paid estimate on the honest lifted contact law,
not a replacement of mu by Lebesgue measure. If Q_t>=q_* I on
the time interval, its squared phase transport cost is <=alpha C_H/q_*.
For probability carriers this is the corresponding W2 upper bound;
for finite occupations it is simply the stated coupling cost.

Suppose the senders are in a fixed compact set and Q_t is fixed and
uniformly positive on a compact time interval. JPE J5 puts EVERY
contact in a fixed compact transported ellipsoid. The literal native
height bounds give alpha F<=C_K there (at fixed alpha followed by
the prescribed classical-stage limit, uniformly for small alpha on
fixed compact sets), hence G>=c_K>0. Since

    -log r<=c_K^(-1)(1-r),       c_K<=r<=1,

C2 proves

    int F(t,z')dpi<=c_K^(-1) C_H.                 (C3)

For noncompact sender carriers retain their compact restriction;
omitted mass/height and any varying Q or growing contact radius must
be paid separately. C3 does not assert an arbitrary global tail transfer.

## 3. Exact one-sided original source, with the time direction explicit

If the actual original equation is (Y+L_k)F=A with |A|<=A_*,
the classical full-receiver chain identity gives

    (Y+L_k)G=-(alpha/2)G A+B_G>=-alpha A_*/2,
    B_G=int [G(F')-G(F)+(alpha/2)G(F)(F'-F)]k nu>=0. (C4)

No upper bound for B_G is used. At a finite classical stage its full
receiving integral is the actual chain-rule remainder. Reverse time:
s=-t, f(s,x,v)=G(-s,x,v), Y_rev=partial_s-v dot grad_x. Then

    (Y_rev-L_(k_rev))f=(alpha/2)G A-B_G
                         <=alpha A_*/2.          (C5)

Thus f is a forward SUBsolution in this reversed kinetic direction.
Under exactly JPF's attained smooth-face and legal-source premises,
its one-sided comparison consequently has the paid quadratic error,
upper source alpha A_*/2, and the additional favorable terms
-sum theta_i B_G(z_i)-sum theta_i D_i. The affine drift is now -v;
the transported quadratic uses that drift and has the same Q_vv
scaling. No nonsmooth or boundary extension of JPF is supplied here.

C1--C3 are independent of any such envelope differential theorem.
They give the new actual source-to-contact height and displacement
resource. A contact normal-image estimate and transfer of actual
receiving laws remain separate unresolved obligations.
