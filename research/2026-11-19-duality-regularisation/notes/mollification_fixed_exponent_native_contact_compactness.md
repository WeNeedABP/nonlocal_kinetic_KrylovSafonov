# Fixed-exponent native contact compactness from a second sharp blowup

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: new auxiliary consequence of the inherited sharp-native and VSG
theorems; independent audit requested. The compactness radius is NOT
claimed uniform as alpha tends to zero.

Complete sources read:

- STF, `research/legacy-root/notes/2026-10-27a/same_time_sharp_failure_profiles_20261027a.md`,
  blob `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`, especially Sections 3--5;
- NCI, `research/2026-11-04-window/root_native_classical_failure_interface.md`,
  blob `c45d18bd327ed2d39805ddb4a85b829cb6dd9aa8`, especially Sections 1--3;
- ZBU32, blob `13364903477669cc33c67f721b252a011b191c57`;
- VSG32, `research/2026-11-19-morning-continuation/notes/native_velocity_only_synchronous_small_gap_gate.md`,
  blob `d886512797f8cd866949ad27751d2138b5a099c5`, Sections 6--8.

The source hashes refer to the complete statements, not to summaries.
The following argument does not assert coercivity merely from the
growth of G_i. The geometric cancellation exhibited in the preceding
tail-escape note is real. Here the ORIGINAL native equation and its
arbitrarily long future strips enter through a second sharp blowup.

## 1. The exact inherited native class

After the common research-time reflection, STF supplies U_alpha on
ALL future times t>=0, with

    |U_alpha(t,z)-U_alpha(t,z')|<=d0(z,z')^alpha,
    |U_alpha(t,x,v)|
       <=C[1+t^(alpha/sigma)+|v|^alpha+|x|^(alpha/(1+sigma))],
    d0((x,v),(y,w))=(|v-w|^8+|x-y|^(8/(1+sigma)))^(1/8). (C1)

It satisfies the homogeneous reflected viscosity sandwich for the
same stable ellipticity interval. More specifically, NCI retains the
ORIGINAL classical failure sequence converging locally uniformly on
every fixed future compact, with original residual tending to zero,
local same-time seminorm tending to one, and a vanishing original
far-receiver tail. This stronger provenance will be preserved below.

VSG32 gives structural numbers alpha_*>0 and tau_*>0 such that no
exact unit-sharp native profile of this class, with
`0<alpha<alpha_*`, can have normalized spatial anchor separation at
most tau_*. Its proof fixes tau_* before taking its classical limit
and then uses small alpha. In particular it excludes an exact
same-position, unit-velocity sharp pair.

Fix one such alpha throughout the compactness argument. Also keep
alpha below the inherited moment ceilings and
`min(1,8sigma/(1+sigma))`.

## 2. An escaping low contact creates a velocity-dominated sharp pair

Use the exact ZBU original fields

    h_0=[U_alpha+B_1-1+C_*alpha t]/alpha,
    h_1=[B_0-U_alpha+C_*alpha t]/alpha.                (C2)

Let t_n remain in one compact interval [0,T0], let c_n be bounded,
and suppose for one fixed color i and finite H that

    z_n=(a_n-c_n v_n,v_n),
    |a_n| bounded,       |v_n|->infinity,
    h_i(t_n,z_n)<=H.                                   (C3)

Let `r_n=d0(z_n,0)`. Then r_n/|v_n| tends to one and

    x_n/r_n^(1+sigma)->0,
    |v_n|/r_n->1.                                     (C4)

Indeed |x_n|=O(|v_n|), whereas the kinetic spatial scaling has power
1+sigma>1. For either ballistic anchor, the gauge calculation in the
tail-escape note gives

    B_j(t_n,z_n)/r_n^alpha ->1.                        (C5)

Choose e_i=1 for i=1 and e_i=-1 for i=0. Equations (C2)--(C5), the
boundedness of U_alpha(t_n,0), and the fixed-alpha fact r_n^alpha->infinity
imply

    e_i[U_alpha(t_n,z_n)-U_alpha(t_n,0)]/r_n^alpha ->1. (C6)

The quotient is at most one by the exact unit sharp modulus. Thus
this is a genuine sequence of near-maximizing sharp pairs; its deficit
tends to zero at this FIXED alpha. The finite height H disappears only
because r_n^alpha tends to infinity.

## 3. Second rescaling and compactness

Define on every future s>=0

    F_n(s,x,v)=e_i[U_alpha(t_n+r_n^sigma s,
                          r_n^(1+sigma)x,r_n v)
                                  -U_alpha(t_n,0)]/r_n^alpha. (C7)

This is the exact kinetic dilation with a time translation and a
constant vertical shift. The zero reference velocity makes a further
Galilean term unnecessary; an initial common Galilean change can
always arrange that convention. The reflected extremal equation and
its structural ellipticity interval are unchanged.

Each F_n has same-time seminorm at most one and F_n(0,0,0)=0. The
growth bound (C1) gives, on every fixed future time interval,

    |F_n(s,x,v)|<=C[1+s^(alpha/sigma)+|v|^alpha
                                       +|x|^(alpha/(1+sigma))], (C8)

with C independent of n. STF's phase-envelope temporal argument now
applies to this globally controlled family, at the fixed exponent.
It gives local time equicontinuity along characteristics; together
with the same-time estimate this gives local uniform compactness.
The complete tails are uniformly integrable because alpha<sigma.
Fixed-order patched-test stability therefore preserves both original
extremal inequalities.

After a subsequence, the normalized velocities in (C4) converge to
a unit vector e. The limit F has

    F(0,0,0)=0,       F(0,0,e)=1,
    |F(s,z)-F(s,z')|<=d0(z,z')^alpha.                  (C9)

It has the full future strip, the same growth class, and the same
homogeneous reflected viscosity sandwich.

## 4. The original classical provenance can be retained

One need not infer a new classical realization from viscosity
regularity. For each fixed n, first choose the dilation r_n and the
original compact

    0<=t<=T0+r_n^sigma n,
    |x|<=r_n^(1+sigma)n,
    |v|<=r_n n.

This is a finite compact. Only THEN choose an index m(n) in NCI's
original classical sequence. Require its approximation error there
to be at most r_n^alpha/n, its rescaled residual to be at most 1/n,
its same-time seminorm there to be at most 1+1/n, and its available
source/receiving boxes to contain that compact with growing margins.
All conditions are possible by NCI at each fixed n.

Also choose m(n) so the ORIGINAL far-tail charge after dilation is
at most 1/n. NCI's charge is a vanishing multiple of
`R_m^(alpha-sigma)`; the extra fixed-n multiplier is
`r_n^(sigma-alpha)`. Since sigma>alpha, choosing m(n) farther out
achieves this without altering any original row or receiver.

Dilate these original classical fields exactly as in (C7), subtracting
their own value at (t_n,0), and retain their original rescaled rows.
They converge to the same limit F on expanding compacts, have residual
tending to zero, local sharp seminorm tending to one, and paid full
receiving tails. Intermediate tails follow from the same-time estimate
and the bounded rescaled value at the reference point; exterior tails
are the original NCI charge just specified. The near-sharp anchor
contrast tends to one by (C6).

Thus F has precisely the classical native provenance required by
MAP/ZBU/VSG. No unproved post-limit mollification, change of kernel,
or transfer of a source budget to another law has been introduced.

## 5. Contradiction and the valid compactness conclusion

The exact pair (C9) has spatial separation zero. It contradicts the
already established VSG32 gate at this sufficiently small fixed alpha.
Therefore (C3) is impossible.

Consequently, for each fixed sufficiently small alpha, each finite
T0,H, each bounded set of c values, and each bound on a, the sets

    {(t,a,v):0<=t<=T0, |a|<=A0,
                         h_i(t,a-cv,v)<=H}

have bounded v. The bound may depend on alpha and on the native
profile. Continuity then gives compactness on closed parameter sets.

In particular, for fixed Q>0 and a compact forecast-output region,
every finite low sublevel of

    inf_(a,v) [h_i(t,a-c(t)v,v)+Q|Y-a|^2]            (C10)

has a compact set of competitors, because the quadratic term bounds a.
The infimum is attained, all low contacts are confined, and the
envelope is continuous on compact time/output sets.

## 6. Transfer to ZBU's classical low-contact source buffers

At a fixed alpha use ZBU's full corrected h_(i,j). On its 2R_j
approximation box,

    h_(i,j)>=h_i-delta_j/alpha,

because the exterior correction is nonnegative. Hence a low contact
inside that box lies in the fixed-alpha compact furnished above once
j is large. Outside the 2R_j box, the full correction contributes at
least 2M_j while the raw field has magnitude at most M_j. Moreover
the opposite barrier tends to infinity with the departing phase radius.
Thus such exterior points cannot have height at most a fixed H for
large j. This retains all true exterior values rather than replacing
them by a killed value.

All low contacts therefore lie in one fixed compact, at this alpha,
for large j. That compact is eventually inside the original source
box. Uniform convergence on it identifies the corresponding
unpenalized envelopes locally. A bounded smooth concave cap which is
the identity up to a fixed level L>H preserves this low-contact
argument while making the full receiving field bounded.

The zero-velocity-penalty source comparison (Z1) is therefore legal
on guarded low strips for this native class, at fixed alpha. The
common actual forecast-row and mollification constructions can retain
their full original receiving-curvature and gap reserves with NO
velocity-penalty source. Their remaining source is the original
normalized C0, plus declared smoothing/sign/core/tail charges and the
conditional-label Jensen term proportional to `(Qc^2)^(sigma/2)`.

## 7. What has not been made uniform

This argument deliberately fixes alpha BEFORE sending the escaping
radius to infinity. For a sequence alpha_n->0 and r_n->infinity,
one need not have r_n^(alpha_n)->infinity. The error removed in (C6)
can then remain of normalized size comparable to H. No bound
`R(H)=exp(C H)` uniform in alpha has been proved here.

That distinction matters for a later native limit or a rare receiving
cohort: compactness at each classical stage does not itself give a
uniform lower receiving mass. The new result makes the B=0 native
source construction legitimate in its stated order; the original
uniform low-set/receiving comparison still needs an additional estimate.
