# Smooth sender weights pay full contact curvature and material derivative

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **SCT35-contact** (distinct from earlier windows' SCT identifiers).
Status: **written auxiliary theorem; independent audit requested**.
This controls the original coefficient residual on a contact feature itself.
It does not control the full original field between contacts and does not
identify the contact law as an original forward occupation.

## 1. Exact setting and the smooth-weight premise

Use GQL35 `contact_growing_quadratic_logarithmic_displacement.md`, exact
`dbdea3a62e34c72062c6db643eb04421d3bdcbfd`, with its same obstacle G,
same original contact rows, same increasing q(r), q_f, v_q=l/h, and
the paid quantity E_alpha in G9. Let rho_r be the live constant-reference
measure. Let C=-B be its phase drift in increasing reference time r.
All original fields below are evaluated at physical time t0-r.

Choose a NONNEGATIVE smooth compactly supported sender weight w(r,z),
supported strictly inside (0,h) and the legal reference-source region.
Assume for some finite M_w independent of alpha and the classical stage
the two measure dominations

    w(r,z) dr dz <= M_w dr rho_r(dz),
    |partial_r w+div_z(Cz w)| dr dz <= M_w dr rho_r(dz).   (S1)

This is an explicit additional premise on the reference carrier. For
example it holds for a fixed smooth w, with its derivatives, supported
where the live reference density has a uniform positive lower bound.
No lower-density theorem for an ORIGINAL rough-row law is assumed.
The same w may be used for two contacts only if S1 holds for both actual
reference carriers; their overlap is a separate reference-kernel check.

Lift this smooth sender by the very same active contact kernel:

    mu^w(dr,dy)=dr dz w(r,z) kappa_(r,z)(dy).

Write e_i=1-G(t0-r,y_i), e=sum theta_i e_i and
V_Q=delta-e. GQL gives delta=e+V_Q and E_rho delta/q(r)<=E_alpha.
The obstacle obeys the actual one-sided contact inequality

    YG <= L_(k_i)G+A alpha-B_G,    B_G>=0.         (S2)

All receiver integrals are full. The following curvature and material-
derivative conclusions need only S2, not a two-sided source equality.

## 2. The signed material derivative is paid without differentiating contacts

The varying-quadratic time identity gives almost everywhere at a sender

    sum theta_i YG(t0-r,y_i)=YU(t0-r,z)-v_q V_Q.   (S3)

This identity holds for the chosen active representation, with original
contact rows and contact values unchanged. With

    D_C w=partial_r w+div_z(Cz w),

integration by parts in the smooth sender variables yields

    int w YU = int U D_C w = -int delta D_C w.     (S4)

The constant term vanishes because w is compact in space and time.
Here physical Y=-partial_r-Cz dot grad_z on pulled-back fields, so S4
has the displayed sign. By S1 and GQL,

    |int YG dmu^w|
       <= M_w h q_f (1+v_q) E_alpha.             (S5)

Only the original contact values of YG are used in the left side. No
regularity or time derivative of the contact selection was invoked.

## 3. Full absolute paired velocity curvature

At a genuine contact y_i, G=U and G<=U globally, while D^2 U<=Q.
Consequently for every velocity mark w'

    (delta_(w')^2 G(y_i))_+
       <=min(q(r) K_0 |w'|^2,2e_i),              (S6)

where K_0 bounds the velocity block of Qbar. Set

    P(y)=(1/2)int (delta_(w')^2 G(y))_+ nu(dw'),
    N(y)=(1/2)int (delta_(w')^2 G(y))_- nu(dw').

The exact radial split used in the envelope theorem and concavity of
r^gamma, gamma=1-sigma/2, give

    int P dmu^w <= C M_w h q_f E_alpha^gamma.      (S7)

Indeed averaging the contact e_i^gamma costs at most delta^gamma;
at each r, Jensen under the subprobability rho_r gives
int delta^gamma d rho_r<=[q(r)E_alpha]^gamma. Since beta+gamma=1,
the resulting scale is q(r), not q(r)^beta alone.

Ellipticity and S2 imply at every contact

    lambda N <= Lambda P-L_k G
             <= Lambda P-YG+A alpha-B_G.         (S8)

Integrate S8, drop the favorable B_G, and use S5--7. Since the total
mass of mu^w is at most M_w h, this proves

    int (P+N) dmu^w
       <= C_w [q_f E_alpha^gamma
                +q_f(1+v_q)E_alpha+alpha].       (S9)

Constants C_w depend only on the displayed structural parameters,
h, A and M_w. In particular the COMPLETE absolute paired curvature
is paid, including all large velocity receivers and both signs.

Thus

    int |L_k G| dmu^w
      +int |(L_k-L_lambda)G| dmu^w
       <= C_w [q_f E_alpha^gamma
                +q_f(1+v_q)E_alpha+alpha].       (S10)

This is stronger than a squared first-difference estimate for the
particular coefficient residual applied to G. It is not a bound for
the coefficient residual applied to every bounded test.

## 4. Absolute material derivative, and smooth functions of the feature

From S2, (YG)_+<=|L_kG|+A alpha. Together with the signed estimate S5,

    int |YG| dmu^w
       <= C_w [q_f E_alpha^gamma
                +q_f(1+v_q)E_alpha+alpha].       (S11)

All quantities are first evaluated at a fixed classical stage, so there
is no integrability ambiguity in deriving positive and negative parts.
The estimates themselves are uniform at that stage's prescribed limit.

If Phi:[0,1]->R is C2 with bounded first two derivatives, then

    |delta_(w')^2 Phi(G)|
       <= ||Phi'|| |delta_(w')^2 G|
           +(||Phi''||/2)[|G(y+w')-G(y)|^2
                           +|G(y-w')-G(y)|^2].   (S12)

The GQL full jump-energy estimate and S9 therefore pay complete paired
curvature of Phi(G), while S11 pays |Y Phi(G)|. The contact law also has

    int |Phi(G)-Phi(1)| dmu^w
       <= ||Phi'|| M_w h q_f E_alpha.            (S13)

No nonlinear companion depending on a second field is silently covered
by S12. Such a common-feature conversion must retain the companion's
derivatives, its receiving floors and its tail terms, as in CMF34.

## 5. A feature-specific test of the original-row residual

Let J_k=(L_k^*-L_lambda)mu^w as in PCS35. For a fixed smooth compact
test phi, the full product identity gives

    <J_k,(G-1)phi>
       =int [(G-1)(L_k-L_lambda)phi
              +phi(L_k-L_lambda)G
              +Gamma_(k-lambda)(G,phi)] dmu^w.   (S14)

The first term is paid by the original contact deficit, the second by
S10, and the third by Cauchy--Schwarz and the complete GQL jump energy.
Therefore

    |<J_k,(G-1)phi>|
       <= C_(w,phi) [q_f E_alpha^gamma
             +q_f(1+v_q)E_alpha+alpha
             +sqrt(q_f E_alpha)].               (S15)

An identical statement applies to Phi(G)-Phi(1) using S12--13.
The test is changing through G, but the bound follows from exact
contact source/curvature identities; it is not an application of the
fixed-smooth-test stress bound to an uncontrolled native derivative.

## 6. Schedule and precise remaining interface

Use the logarithmic schedule in GQL with q_f=alpha^(r_*) and r_*>0,
c+r_*<1. Then E_alpha tends to zero at its stated inverse-log rate,
v_q is of order log(1/alpha), and EVERY right-hand side S9--S15 tends
to zero. The polynomial q_f factor pays the extra logarithm in S5.
For q_f fixed, that extra factor cannot be silently discarded in the
orders where log(1/alpha)E_alpha fails to vanish.

The conclusions remain contact-law statements. PCS35's positive stress
identity still leaves the stress current paired with the changing native
feature, or equivalently original field values on spatial segments between
senders and contacts. S15 pays the original-row residual on the OWN contact
feature; it does not identify two opposite features on a common source,
nor pay that off-contact segment term. The periodic-stripe diagnostic has
zero velocity curvature and small contact material derivative and remains
compatible with this theorem. Its missing full original source away from
contacts is exactly the information a subsequent bridge must retain.
