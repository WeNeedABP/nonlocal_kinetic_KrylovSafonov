# HBS30 — Hilbert-ball mark profiles and a class-preserving Hölder selector

Date: 2026-11-18. Version 3. Author: `/root/communication`.
**Complete restricted-class deduction; independent audit requested.**

The Gaussian-amplitude occupation argument is HAO30, frozen source
`0cb62d1a2a6a0c079fcea5fadec94d11fc82d9a1`, independently reviewed in
`d784e19ede76506a6a8596913c6940d22a74500a`. The anchored Hilbert
Bregman argument below was supplied by `/root` after `/root/repository_identity`
correctly rejected an unanchored vector claim. The general anchored
occupation theorem is now frozen as HBP30,
`scalar_anchored_hilbert_feature_occupation.md`, blob
`aeeb6264a2e1b75bce992bd4bc507c186fc17df9`.

The new point here is the exact infinite-dimensional ball selector
and its complete classical comparison interface. HMC30 and its
dependency audit `dc7644932478307983e07eba1381471a9106ad39` supply the
already checked PH/CB/NB growth and exterior-tail implications. This
note does not replace those implications by a density-to-hitting claim.

**Inherited-result guard.** The inherited AHE source,
`bb5dd8a68045c68edd1230d1c2add19aca887eea`, already proves L log L
occupation for an angular summand plus bounded Hilbert features and
a logarithmic square remainder. AWH,
`0b64fc679584db026487d014aca8e9a77b1a8181`, already gives the associated
classical Hölder window theorem. Both were read in full before this
version. The bounded Hilbert-feature strategy and its direction-independent
Hilbert Hölder scope are inherited. HAO/HBP strengthen the quantitative
occupation conclusion to L^gamma without initial moments; the proof
below is a direct ball-selector deduction from that input. The feature
in this note may itself depend on omega; AHE's Hilbert state feature
does not, apart from its separate scalar angular summand. No claim of
an exact inclusion or strict separation between every such directional
example and AWH's window class is made here.
In fact AHE1's directional Hilbert energy lemma has constants uniform
in the chosen direction; applying that lemma to a direction-indexed
feature and integrating directions already extends its analytic
entropy payment. This observation needs no angular point-evaluation
functional. AWH's stated compactness/selector theorem has its own
explicit feature convention; the direct selector below is checked
without changing that historical statement.

## 1. Class and conclusion

Let H be any separable real Hilbert space. Let

`m(t,r,omega)` be a deterministic real profile and
`b(t,r,omega)` a deterministic H-valued profile,

both jointly measurable and even in omega. Assume the **whole unit
ball is elliptic**, namely

`lambda <= m-||b||_H <= m+||b||_H <= Lambda`                 (1)

at almost every deterministic argument, with admissible representatives
elsewhere. In particular `||b||<= (Lambda-lambda)/2` and
`lambda<=m<=Lambda`. For every predictable even H-valued angular
feature `A_t(omega)` with `||A_t(omega)||<=1`, set

`q_t(r omega)=m(t,r,omega)+<b(t,r,omega),A_t(omega)>_H`.       (2)

The feature can depend on the complete preceding physical history.
The row is always between lambda and Lambda and increment-even.

Every existing conservative kinetic martingale law with this row,
`X'=V`, no continuous velocity covariance, and zero symmetric-truncation
velocity drift satisfies the HAO phase occupation estimate for some
gamma>1, with gamma and its constant depending only on

`d, sigma, lambda, Lambda`,                                 (3)

not on H, its dimension, or the deterministic profiles. No initial
moment is required.

For a classical equation, let `A=A(t,x,v,omega)` be any measurable
even feature in the same unit ball. Then the repository's Euclidean
interior Hölder estimate holds for the resulting kernel (2), with
only the dependencies (3), in the classical domain stated in CB7.
In particular local continuous C1 regularity in time/position and
C2 in velocity suffices; the stated uniform absolute paired-increment
domain is also covered. A merely conditionally convergent PV-only
interpretation is not asserted.

An unnormalized ball `||A||<=R` is equivalent after replacing A by
A/R and b by Rb, provided (1) is imposed with R||b||. The R=0 case
is the deterministic additive row and needs no feature debit.

## 2. Correct anchored occupation input

The unanchored perspective `||Q||^2/p^(2-gamma)` alone does **not**
control the unweighted feature difference uniformly: take the first
feature zero, the second nonzero, and let the second density vanish.
No such false estimate is used here.

Use instead

`V_gamma(p,Q)=p^gamma+||Q||^2 p^(gamma-2)`.

For `1<gamma<=2` this is jointly convex. At endpoints `(u,uA)` and
`(v,vB)`, with `||A||,||B||<=1`, its Bregman divergence satisfies

`B_V((u,uA),(v,vB)) >= (1/3)u^gamma ||A-B||^2`.             (4)

Here is the full dimension-free proof. Put U=(1,A), V=(1,B) in
`R direct-sum H`, and decompose `U=rV+W`, with W perpendicular to V.
For t=v/u, division of the Bregman divergence by u^gamma gives

`||W||^2+||V||^2[r^2-(2r+gamma-2)t^(gamma-1)
                           +(gamma-1)t^gamma]`.

The scalar bracket is nonnegative for every real r and positive t,
by convexity of `q^2 p^(gamma-2)` (or by its direct minimization in
t). The first coordinate of W is `1-r`. Orthogonality therefore gives

`||A-B||^2=||U-V||^2
 =(r-1)^2||V||^2+||W||^2
 <=(1+||V||^2)||W||^2<=3||W||^2`.

This proves (4). Notice that the first coordinate is essential.

At fixed physical time and direction, let the vector coefficient
measure be

`Q_{t,omega}(dz)=E[A_t(omega)1_{Z_t in dz}]`.

It is a bounded-variation Bochner measure dominated in norm by mu_t.
After the actual Gaussian observation, write p for the scalar density,
Q for its vector convolution, and `Abar=Q/p`. Conditional Jensen gives
`||Abar||<=1`. Because m and b are phase independent, the actual
observed row is exactly `m+<b,Abar>`. Its endpoint contrast satisfies

`|qbar(y')-qbar(y)|^2
 <=((Lambda-lambda)^2/4)||Abar(y')-Abar(y)||^2`.              (5)

Apply HAO's comparable-density native inequality to the actual scalar
row. Its full lambda stable coercivity is unchanged. The nonnegative
debit in (5) is paid by the Hilbert Gaussian Jensen gap using (4).
The exact bridge `G_{2u}=G_u*G_u` uses the Hilbert squared-norm triangle
inequality in place of the scalar one. Thus the entire ray/radius
debit has HAO's same heat-subordination and covariance-telescope
bound, with potential at the fine face at most `2 p^gamma`.

All vector integrals are Bochner integrals of bounded features;
separability gives their measurable versions. Equivalently one can
project onto finitely many Hilbert coordinates, use the dimension-free
inequalities, and pass by monotone convergence of the squared norms.
This does not change the actual scalar row or its conditional feature.
No coordinatewise derivatives or summation of independent scalar
debits is introduced.

HAO's copy absorption, super-exponential amplitude cascade, and
fine-face absorption now give its occupation conclusion with only
(3). This establishes the input used below without needing a formal
unpublished Hilbert theorem.

## 3. Exact selector over the whole ball

Use the nonnegative compact-velocity cutoff supersolution G in CB7.
For each direction define the H-valued radial integral

`J_{b,omega}G(t,x,v)
 = (1/2) integral_0^infinity b(t,r,omega)
     [G(t,x,v+r omega)+G(t,x,v-r omega)-2G(t,x,v)]
                                      r^(-1-sigma)dr`.     (6)

It is Bochner integrable: its norm is bounded by the structural bound
for b times the absolutely integrable paired increment of G. Angular
integration is finite as well. It is jointly measurable and even in
omega. For every fixed good time, it is continuous in the sending
phase in H norm, by the uniform small-increment estimate and dominated
convergence on the remaining marks.

The operator in the feature A is exactly

`L_qG=L_mG+integral_S <A(t,x,v,omega),J_{b,omega}G> d omega`.

The class infimum over the unit ball at each direction is therefore

`M_ball^-G=L_mG-integral_S ||J_{b,omega}G|| d omega`.        (7)

An exact jointly measurable even minimizer is

`A_min=-J_{b,omega}G/||J_{b,omega}G||` when J is nonzero,
and `A_min=0` when J is zero.                              (8)

This is a genuine infinite-dimensional ball minimizer, not a
coordinatewise sign choice. Its norm is at most one, and (1) ensures
that every selected scalar row is in the original ellipticity interval.
There is no compactness or measurable-selection premise left in (8).

The baseline m and profile b may be only time measurable. At almost
every fixed time, Fubini gives the original cutoff supersolution
inequality at almost every phase. The right side of (7) and the
classical kinetic derivative are continuous in phase at that time,
so their inequality holds at every required phase point. One
deterministic null set of times remains and has zero contribution to
every stopped Dynkin time integral. This is precisely HMC/TWK's
time-measurable repair, now with the norm-continuous integral (6).

## 4. Constructible rows, all true exits, and the Hölder passage

For eta>0 restore lambda at all marks `|w|<eta`. In the class notation,
this replaces m by lambda there and b by zero there. Outside that
ball keep the exact selected row (8). Condition (1) is preserved,
and the occupation estimate remains uniform in eta.

The resulting law is explicitly constructed from an additive symmetric
lambda-stable small-jump process and finite Poisson proposals outside
eta, with the actual Borel acceptance probability. It has the strong
Markov restart and stopped classical Dynkin formula of CB7a. The
change of tested generator on a fixed comparison compact is at most

`C(Lambda-lambda)||D_v^2G|| eta^(2-sigma) ->0`,             (9)

or the corresponding uniform absolute small-increment bound in the
broader stated classical domain. Add its nonnegative time correction
before using stopped comparison. Every true velocity overshoot keeps
the actual nonnegative receiving value; spatial exit is continuous.

The unrestricted phase occupation estimate bounds the genuine
pre-exit projected occupation of a time-position set B by

`C |B|^((gamma-1)/gamma)`

in normalized bounded velocity boxes, uniformly in the start and eta.
This is the PO premise used by PH1/CB3. The separate CB2 open-box
accessibility proof uses only the original ellipticity and actual
characteristics; its auxiliary finite steering change of law need
not stay in this ball class. All growth and covering constants are
therefore uniform.

Initial essential-norm clipping and the compact velocity cutoff have
exactly the same justification as CB7/HMC. Send (9) to zero for each
fixed solution and each fixed oscillation invocation. CB3--CB6 then
give uniform one-scale oscillation reduction. The NB2 exterior-tail
iteration applies because time reversal, Galilean transformations,
and kinetic scaling preserve (1), with correspondingly transformed
deterministic m and b. It gives the requested Euclidean interior
Hölder norm bound for this proper class, including the essential
norms and full exterior velocity strip.

## 5. A useful countably infinite example and the limitation

Let `H=ell^2`, let `I_j(t,omega)` be disjoint deterministic radial
sets, and put

`m=(lambda+Lambda)/2`,
`b(t,r,omega)=((Lambda-lambda)/2)e_j` for r in I_j,
with b=0 off their union.

The sending feature may be ANY measurable even sequence
`A(t,x,v,omega)=(a_j)_j` with `sum_j |a_j|^2<=1`.
Thus infinitely many phase-dependent radial coefficients are allowed
at one fixed structural budget. In particular the active shell may
be chosen measurably from the sending phase by taking A to be one
signed basis vector. No regularity of that choice is imposed.

This does not permit independent unit-size signs on infinitely many
shells at the same sending phase: that vector has infinite norm.
RPC30's independent-sign factorization obstruction prevents obtaining
such a uniform ball representation from the target's ellipticity
alone. The general folded research selector has no established ball
budget. The unrestricted exact target remains unresolved.

## Version record

Version 1 is `4255189839d9837d41f14aaf7f08cece25716038`.
Version 2 adds the now-frozen HBP30 source citation and this record;
the proof and theorem are unchanged.
Version 2 is `822787cb7747353ba04a502926dc71f2e081a98e`.
Version 3 adds the inherited-result guard after directly reading AHE
and AWH. The mathematical proof and theorem remain unchanged.
