# Bounded-moment charts with finite source-time measures

Date: 3 November 2026. Author: `/root`, extending the bounded-monotone
chart derived by `/root/trace_geometry`. The nonconservative
determinant was independently checked by both other workers.
Status: auxiliary theorem; full independent audit requested.
No cemetery population, local momentum conservation, or global
velocity moment is part of the abstract chart construction below.
Its exact cumulative-balance premise is stated and paid separately
in the inherited nonlinear FPE application.

## MC1. Finite-source data, including the necessary cumulative premise

There is one position and one velocity. Let nu(dt,dx,dv)=nu_t(dx,dv)dt
be positive with sup_t nu_t(R^2)<=M on a buffered finite interval.
Assume its local absolute first velocity flux is finite. The original
even full stable upper row K, at any 0<sigma<2, and a finite signed
phase source Q satisfy the phase equation. Bounded-jump rows are
included by setting the unused tail to zero.

Fix psi(v)=arctan v and B=pi/2. Define

    rho=int nu(dv),     j=int v nu(dv),
    m_psi=int psi(v)nu(dv),
    P_psi=int v psi(v)nu(dv)>=0.

For eta=1, psi, and each compact smooth velocity test, let s_eta be
the COMPLETE entropy source, with s_1=q=int Q(dv). Assume the exact
spatial cumulative balances

    F_x=rho,          F_t=G_1-j,
    (C_psi)_x=m_psi,   (C_psi)_t=G_psi-P_psi,
    (C_eta)_x=rho_eta, (C_eta)_t=G_eta-j_eta,           (MC1)

where F,C_eta are the genuine cumulative phase measures and G_eta
the cumulative s_eta. In particular |F|<=M and |C_eta|<=M||eta||.

MC1 is NOT inferred merely from constant global mass, a locally
written phase equation, or an unproved flux condition at infinity.
It is paid for BMC's actual path laws by their bounded spatial-
primitive identities. It is also paid in inherited nonlinear FPE's
bounded-jump fixed-h moment scope, where its weighted global first
velocity moment permits the cumulative test. The present theorem
does not silently extend that FPE result to an arbitrary unverified
full-tail entropy-weighted law.

Let beta be a finite positive TIME MEASURE on a slightly enlarged
interval such that, uniformly in physical x,

    |G_1|(dt,x)<=beta(dt),
    |G_psi|(dt,x)<=C_psi beta(dt),
    |G_eta|(dt,x)<=C_eta beta(dt).                    (MC2)

Here the cumulative source is a measure in t and a bounded kernel
in x; these inequalities have that precise meaning. One can take
beta to contain the time projection of |Q| and M(t)dt, since the
original full stable upper row bounds L_K eta and L_K psi. No time
density or absence of source atoms is assumed.

Extend the genuine endpoint phase laws by free streaming when a
global construction is useful, retaining any actual endpoint atom
with its chosen one-sided convention. The extensions have zero
entropy source and bounded cumulative functions. It is enough to
work with smooth physical cutoffs inside a common buffer; sharp
endpoint versions must be recorded separately. Exterior focusing
and discontinuous cumulative source-time traces are allowed.

## MC2. A source measure supplies the clock

Choose the constant C0 so large that

    C0>=C_psi+2B+2.

With an arbitrary fixed origin s, set the nondecreasing clock

    A(t)=t-s+C0 beta((−infinity,t]).                  (MC3)

It can jump at a source-time atom. Do NOT declare a continuous
forward chart there. Convolve A, F, C_psi, all phase moments,
entropy/source fields and the ENTIRE physical current with the
same positive compact base observation. The time convolution of
beta is denoted beta_e. At positive scale,

    A_e'=1+C0 beta_e,
    |G_1,e|<=beta_e,      |G_psi,e|<=C_psi beta_e,
    |G_eta,e|<=C_eta beta_e.                          (MC4)

These bounds follow from positive convolution of MC2, even for a
singular continuous time measure or a time atom. Spatial integration
of a cumulative source does not increase its total time variation.
All observed moment and source fields below share this same scale.

Define

    S_e(t,x)=(A_e(t)-C_psi,e(t,x), x+F_e(t,x)),
    a_e=A_e'-G_psi,e.

Then

    DS_e=[[a_e+P_psi,e,-m_psi,e],
          [G_1,e-j_e,1+rho_e]],
    a_e>=1+(2B+2)beta_e>=1+2B|G_1,e|.               (MC5)

The last extra off-diagonal entry is the actual mass source. Dropping
it would incorrectly import BMC's locally conservative hypothesis.

## MC3. Coercive determinant and an actual Lipschitz inverse

The monotone covariance is

    COV_e=rho_e P_psi,e-j_e m_psi,e
       =(1/2)int int (v-w)(psi(v)-psi(w))nu_e(dv)nu_e(dw)>=0.

Hence

    J_e=det DS_e
       =a_e(1+rho_e)+P_psi,e+COV_e+m_psi,e G_1,e
       >=a_e+(a_e/2)rho_e+P_psi,e+COV_e.             (MC6)

The observation has finite local moments because |v| is locally
integrable and v psi(v)<=B|v|. Its mass is nonnegative; no observed
positive density is required.

For each t first invert x->x+F_e(t,x), and insert that inverse into
the first coordinate. The derivative of the resulting scalar time
map is J_e/(1+rho_e)>=1/2. That map differs from t-s by a uniformly
bounded amount, depending only on M and total beta. It is therefore
increasing onto R. This proves global smooth invertibility by two
scalar inversions, without a convexity or Hadamard assumption.

The inverse G_e has derivative

    DG_e=J_e^(-1)[[1+rho_e,m_psi,e],
                 [j_e-G_1,e,a_e+P_psi,e]].           (MC7)

Use |m_psi|<=B rho, |j|<=rho+(4/pi)P_psi, and
|G_1,e|<=beta_e<=a_e/(2B+2). MC6 bounds EVERY entry of MC7 by a
fixed constant. Thus G_e is uniformly globally Lipschitz. Its
preimages of compact chart sets remain bounded, and S_e maps
compact physical sets into common bounded chart sets when M and
total beta are bounded.

A subsequence converges locally uniformly to a Lipschitz G. Where
the actual cumulative functions and A are continuous, the forward
maps converge locally uniformly when that continuity is uniform on
the retained compact set, and the resulting S has G(S(z))=z.
At source-time jumps or exterior focusing, only the common observed
completion and its inverse limit are asserted. No unique ordinary
forward value or inverse fiber at a source atom is prescribed.

## MC4. Compact entropy potentials remain uniformly Lipschitz

Put c_eta,e=C_eta,e composed with G_e. Its exact derivatives are

    partial_1 c_eta,e
      =[G_eta(1+rho)-j_eta
                    -(rho j_eta-j rho_eta)-G_1 rho_eta]/J,
    partial_2 c_eta,e
      =[G_eta m_psi+a rho_eta
                      +P_psi rho_eta-m_psi j_eta]/J.  (MC8)

Every quantity on the right is at the same positive observation
scale. Write eta(v)=f_eta(psi(v)). Compact support of eta makes
f_eta bounded Lipschitz on the bounded psi range, extended by zero
at its endpoints. The two pair numerators obey

    |rho j_eta-j rho_eta|<=C_eta COV,
    |P_psi rho_eta-m_psi j_eta|<=C_eta COV.            (MC9)

These are BMC's exact symmetric pair formulas. The single compact
entropy moments are bounded by C_eta rho. MC4--6 also bound all
source terms in MC8, including the NEW -G_1 rho_eta term. It follows
that

    ||c_eta,e||_infinity<=M||eta||_infinity,
    ||grad c_eta,e||_infinity<=C_eta,                 (MC10)

independently of observation scale and of the size/density of beta.
The constant uses the fixed domination coefficients in MC2.
It does not involve an inverse velocity cutoff or a global velocity
moment. A countable compact-entropy family has simultaneous locally
uniform Lipschitz limits.

At a source-time fiber these limits are COMPLETED potentials from
the common observation. They are not assigned the value of an
arbitrary left, right or ordinary representative C_eta(G(y)).
The genuine original pre/post source marks are retained separately.

## MC5. The local ORIGINAL-velocity threshold current

Use RHF's positive renormalized ORIGINAL threshold flux on a fixed
strip |r|<L; r denotes the threshold here, to avoid confusion with
the matrix coefficient a_e. Thus the full original row, at every
0<sigma<2, gives

    T_L=(rho_<r,j_<r,-Z_L),
    div T_L=Q(v<r)dr,
    int_(−L)^L Z_L<=C_L rho.                          (MC11)

Its exact threshold-cutoff faces are part of this definition. For
sigma>1 one may instead use FRC's unrenormalized full-tail hinge;
for a bounded-jump row the original full hinge is also available.
These alternatives have their own explicitly retained threshold
faces. They are not interchanged by dropping an a-independent
vertical correction.

Convolve the full phase, original marked flux, source, current and
chart together. The RHF readout depends only on v,w,r, so this
observation commutes with its positive vertical flux. If desired,
disintegrate the observed original flux over nu_e to get its actual
even upper-bounded conditional row. No original tail is deleted.

For h_r=(rho_<r,j_<r), the observed chart product is

    DS h_r=diag(a,1)h_r+N h_r+(0,G_1 rho_<r),
    N=[[P_psi,-m_psi],[-j,rho]].                      (MC12)

For v>w, the symmetric pair in N h_r is proportional to
(v-w)(psi(v),-1) on w<r<v, and to
(v-w)(psi(v)-psi(w),0) above both endpoints. On the original compact
threshold strip its straddling length satisfies

    |(w,v) intersect[−L,L]|
           <=(1+L^2)[psi(v)-psi(w)].                 (MC13)

This is the minimum derivative bound for arctan on [−L,L]. Therefore
the threshold integral of |N h_r| is at most C_L COV. The other
terms in MC12 are paid by MC6 and |G_1|<=beta. Consequently

    int_(−L)^L |DS h_r/J|dr<=C_L,
    projection_base |vertical pushed T_L|<=C_L rho/J<=C_L.      (MC14)

The WHOLE current has bounded base variation in this chart. No
asymmetric history or phase cutoff was inserted before observation.

## MC6. Normality, physical pushback, and the entire work

Multiply the whole current by any needed smooth physical cutoff
AFTER common observation, and retain its actual divergence terms.
This does not alter the pair formula: the same scalar cutoff
multiplies the complete observed current at that base point.
The chart images of its compact support are bounded by MC3.
MC14 pays the pushed current mass. Its boundary is the push of the
finite actual source and all genuine physical/threshold cutoff faces.

Local normal-current compactness gives a limiting lift That. The
uniformly Lipschitz inverses and their straight homotopy give

    (G,Id_threshold)_# That = the actual localized T_L.           (MC15)

This proves physical pushback without assuming a single-valued
forward map at source atoms. Retain original physical base and source
marks jointly before the limit. They then satisfy z=G(y), including
at time atoms, because observation error and inverse-map error tend
to zero. Original positive and negative source parts may be kept
separately. The construction does not identify an ordinary phase
value at a new completed time fiber.

Compact entropy potentials converge LOCALLY UNIFORMLY by MC10.
Thus their products with the whole finite currents and their finite
boundaries converge without any uniform boundary density premise.
The limiting product rule is legal because horizontal variation
has bounded base density. Its exact smooth work identity is still

    grad c_eta dot Hhat_r
       =[G_eta rho_<r+rho_eta j_<r-j_eta rho_<r]/J.     (MC16)

The G_1 contribution cancels in this WHOLE matrix/inverse product;
it has not been discarded from the determinant or separate gradient.
The work limit follows from div(c_eta That)-c_eta div That. No
unpaired weak product of source and pair pressure is passed.

Uniform local physical flux bounds, if needed for a family, follow
from MC1 itself. For a fixed nonnegative spatial test phi and true
one-sided endpoints,

    int_I int phi P_psi
       =int_I int phi G_psi -int phi[C_psi(b)-C_psi(s)]
       <=||phi||_1[C_psi beta(I)+2BM].                (MC17)

Together with |v|<=1+(4/pi)v psi(v), this pays the local |v| flux
using only the bounded cumulative data and total source measure.
MC17 is used after the exact cumulative balance has been justified;
it is not a substitute for that premise.

## MC7. Uniform short slabs and genuine source atoms

For a family of length-O(h) slabs, suppose M and total beta are
uniformly bounded and the constants in MC2 are structural. Add
c dt, c=1/h, to beta on a fixed O(h) buffer if a nontrivial normalized
clock is needed. Its total mass remains bounded. Choose the compact
observation's time width smaller than a fixed fraction of that buffer,
so beta_e>=c throughout the support of the bounded normalized-time
clamp. On that support,

    Theta_e=vartheta(c[tau_e-s]),
    |grad Theta_e|<=C                              (MC18)

by the first row of MC7 and a_e>=C c there. Compact entropy potentials
and the normalized clock are now uniformly LIPSCHITZ even with
source-time atoms. Current and complete boundary masses on retained
compact sets are uniform by MC14, MC17 and finite total Q. A smooth
interior time cutoff with derivative O(c) contributes at most
O(c int_s^b mass(nu_t)dt)=O(1); its signed face is retained.

Uniform convergence passes the first entropy Jacobians and whole
current work. A limiting velocity distribution, or a compactified
psi-velocity mark with possible endpoint mass, must still be retained
if physical velocities are not uniformly tight. Nothing in MC18
preserves a single ordinary velocity graph across h-dependent
unbounded weights. The source/birth measure need not have a uniform
base density; uniform potential convergence is sufficient for the
WHOLE work passage, but is not a new source-to-active-density anchor.

## MC8. Application to the inherited nonlinear logarithmic age law

Stay in the EXACT bounded-jump scalar whole-graph FPE/FAT scope.
For fixed h use the SAME inherited FPE entropy

    psi_age(z)=(1+z)log(1+z)-z,

and take the positive weight

    nu_h=(1+psi_age(a_h))mu.

The added old law supplies a positive floor. It has no extra phase
source. FPE supplies the finite signed Q_h for the nonlinear part,
including its true non-source Bregman measure. That measure is NOT
assumed absolutely continuous in time. The fixed-h bounded-jump
moment hypotheses pay local absolute first flux and MC1. Compact
velocity eta and the bounded readout arctan have their full sources
bounded by the time projection of |Q_h| plus mass(nu_h)dt.

Let L_c=1+log(1+lambda_0+c), and divide this phase law and its entire
phase source by L_c. LAC's direct bounds give, on an O(h) slab,

    sup_t mass(nu_h/L_c)<=C,
    |Q_h|/L_c on that slab <=C.                       (MC19)

The latter includes the endpoint entropy allowance in LAC's finite
measure bound; it is not converted to a dt density. The resulting
beta has uniformly bounded total mass, and adding c dt on the buffer
costs O(1). MC2 has constants independent of h for each compact eta
and arctan. MC3--7 therefore give a NO-CEMETERY own-chart normal
lift with uniform Lipschitz compact entropy potentials and legal
whole-work convergence on these normalized short slabs.

The actual fixed-h ordinary velocity graph is retained in this
construction because the positive phase weight is applied to the
original law itself. The chart completion at source-time atoms and
every signed source/threshold/time face remain explicit. No whole
graph is inferred for its h-diagonal limit, no ordinary source trace
is assigned on a completed fiber, and no favorable sign is obtained
for MC16 or the receiving-log source gate merely from normality.

## MC9. Remaining obligations and provenance

This theorem supplies the finite-source TIME-MEASURE extension of
BMC, including its missing local mass term. It removes the need for
a cemetery law in this own-chart compact-entropy construction. It
does not prove a Lipschitz transition to an old chart, a positive
normal lift of an arbitrary born history, a graph-closure theorem,
or the unrestricted Holder estimate. Those distinctions remain
essential even though source atoms and nonlinear age weights are
now accommodated within the stated scope.

Dependencies: BMC's bounded monotone covariance and compact entropy
pair algebra; RHF's all-order full-tail local threshold primitive;
FPE/FAT's exact original nonlinear phase source; LAC's direct
logarithmic budgets; and RCC/OCC's full-current inverse-map homotopy
and product procedures. The measure clock, nonconservative
determinant, and explicit finite-source application are derived
above, without treating finite source variation as a bounded density.
