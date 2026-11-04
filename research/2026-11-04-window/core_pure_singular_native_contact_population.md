# A purely singular native contact-path population

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: PSM. Status: explicit auxiliary calibration; independent
audit requested. Dimension one, every fixed 0<sigma<2.

This strengthens the one-color scope of HMC
(challenge_homogeneous_maximizer_compression.md,
blob 6a20a2913ef99f249154da646d2af908cea4a15d).
HMC's inverse winner map had an absolutely continuous Stieltjes part
as well as a singular part. The construction below has a PURELY
singular limiting contact-path occupation. It keeps the actual
quadratic-envelope potential, a smooth classical native field, zero
original source, a fixed future buffer, one fixed stable ellipticity
tuple, and NET's one-color height and curvature budgets.

It rules out a generic lower-Lebesgue-coverage conclusion from those
one-color premises, as well as an upper-density conclusion. It is not
a target counterexample: the normalized complementary sharp low/high
anchors and the expanding native source domains are absent.

## PSM1. A strictly increasing singular distribution with a Holder bound

Fix
\[
\max(0,\sigma-1)<\theta<\theta_0<1.
\]
A two-branch Cantor measure with contraction 2^(-1/theta_0) is singular,
non-atomic, and satisfies a theta_0-Frostman upper bound. Let (J_j)
be a countable family of nonempty intervals compactly contained in
(0,1), forming a basis for its topology. Include their reflected
intervals and choose weights symmetrically. Let ell_j be the length
of J_j and put a scaled copy mu_j of that Cantor measure in J_j.
Choose positive normalized weights with
\[
\sum_j w_j\ell_j^{-\theta}<\infty;
\]
for example normalize 2^(-j)ell_j^theta, after grouping reflected pairs.
Then
\[
\mu=\sum_jw_j\mu_j
\tag{PSM1}
\]
is a symmetric non-atomic probability measure on [0,1], has full
topological support, and is carried by a Borel Lebesgue-null set E
(the countable union of the Cantor supports).

For an interval I, scaling the Cantor bound gives
\[
\mu_j(I)\le C\min\{1,(|I|/\ell_j)^{\theta_0}\}
\le C|I|^\theta\ell_j^{-\theta}.
\]
Thus its distribution function
\[
C(s)=\mu([0,s])
\]
is theta-Holder. Full support makes C strictly increasing; absence
of atoms makes it continuous. It is a homeomorphism of [0,1] onto
itself, with derivative zero almost everywhere. Symmetry gives
\[
C(1-s)=1-C(s),\qquad
\int_0^1[C(s)-s]\,ds=0.
\tag{PSM2}
\]

Set D(s)=C(s)-s on [0,1] and extend it periodically. Its endpoint
values agree, so D is a continuous theta-Holder periodic function.
Define a periodic C^(1,theta) primitive P by
\[
P'(s)=2D(s).
\]
The zero integral in PSM2 makes the primitive periodic. Add a constant
so min P=0.

## PSM2. A bounded periodic potential with a purely singular inverse

Fix b>=1 and a small cell length delta>0, to be chosen once below.
Define the strictly increasing lift
\[
\Psi(v)=v+\delta D(v/\delta).
\tag{PSM3}
\]
Equivalently, for v=delta(j+s), j integer and 0<=s<=1,
\[
\Psi(v)=\delta[j+C(s)].
\]
It is a homeomorphism of the real line, satisfies
Psi(v+delta)=Psi(v)+delta, and maps every cell to itself.

Put
\[
\psi_\delta(v)=b\delta^2 P(v/\delta).
\tag{PSM4}
\]
Then psi_delta is bounded, nonnegative and periodic, and
\[
\psi_\delta'(v)=2b[\Psi(v)-v].
\tag{PSM5}
\]
The objective psi_delta(v)+b(v-c)^2 has derivative
\[
2b[\Psi(v)-c].
\]
It therefore has the unique global minimizer
\[
\beta(c)=\Psi^{-1}(c).
\tag{PSM6}
\]
The objective is strictly convex even though psi_delta itself is not
convex. In distributions its second derivative is 2b dPsi>=0.
There is no positive uniform quadratic convexity constant in the limit.

Since 1+theta>sigma, the bounded periodic potential has bounded full
absolute stable curvature. Scaling gives the explicit estimate
\[
\sup_v\int|\delta_w^2\psi_\delta(v)|
              |w|^{-1-\sigma}\,dw
\le C b\delta^{2-\sigma}.
\tag{PSM7}
\]
Small scaled marks use C^(1,theta) regularity; large scaled marks use
boundedness. The constant C is independent of delta.

Let eta_h be an even smooth nonnegative unit mollifier, positive on
(-h,h). Choose h_n down to zero, much smaller than delta, and set
\[
\psi_{\delta,n}
=\psi_\delta*\eta_{h_n}
-\min_{\mathbb R}(\psi_\delta*\eta_{h_n}),\qquad
\Psi_n=\Psi*\eta_{h_n}.
\tag{PSM8}
\]
Convolution of the linear function with this even mollifier is itself,
so the exact derivative identity remains
\[
\psi_{\delta,n}'(v)=2b[\Psi_n(v)-v].
\]
The distribution dPsi has positive mass in every open interval.
Consequently Psi_n'(v)>0 at every v: its convolution with a mollifier
positive in its interior is strictly positive. Each Psi_n is smooth,
strictly increasing and onto. Its inverse beta_n is smooth and
converges to beta uniformly on compact center sets. The full curvature
bound PSM7 is unchanged by convolution. In particular all these
claims are uniform in n at the FIXED chosen delta.

## PSM3. A positive far-receiver correction cancels the original source

Write
\[
L_0 f=\frac12\int\delta_w^2f\,|w|^{-1-\sigma}\,dw,\qquad
\kappa=2-\sigma>0.
\]
Choose a smooth even function q with
q=0 on [-1,1], q=1 outside [-2,2], 0<=q<=1.
Then
\[
\ell_0=(L_0q)(0)>0.
\]
By continuity choose a FIXED large R such that
\[
\left|(L_0q)(v/R)-\ell_0\right|\le\ell_0/8
\qquad (|v|\le2).
\tag{PSM9}
\]
Let
\[
M=b\delta^{\kappa/2},\qquad
Q_R(v)=M q(v/R),\qquad
c_0=M R^{-\sigma}\ell_0.
\tag{PSM10}
\]
The halo Q_R is nonnegative and vanishes on [-R,R]. Scaling and
PSM9 show that L_0Q_R lies between 7c_0/8 and 9c_0/8 on |v|<=2.

Choose delta sufficiently small, AFTER R, so that PSM7 implies
\[
|L_0\psi_{\delta,n}|\le c_0/8
\tag{PSM11}
\]
for every n. This is possible because delta^kappa is smaller than
delta^(kappa/2). Decrease delta further so delta<1/8 and
\[
\sup_n\|\psi_{\delta,n}\|_\infty+M+2c_0
+C\{b\delta^\kappa+M R^{-\sigma}\}\le b/100.
\tag{PSM12}
\]
Here C may include the fixed halo absolute-curvature constant.
All choices are fixed independently of n and of the amplitude below.

Define
\[
\widetilde\psi_n=\psi_{\delta,n}+Q_R.
\]
It is bounded, smooth and nonnegative. Its global minimum is zero:
the periodic part attains its minimum at points inside [-R,R], where
the halo vanishes. Its full absolute stable curvature is uniformly
bounded by the corresponding terms in PSM12. On |v|<=2,
\[
\frac34c_0\le L_0\widetilde\psi_n(v)\le\frac54c_0.
\tag{PSM13}
\]
Set
\[
a_n(v)=\frac{c_0}{L_0\widetilde\psi_n(v)}
\qquad (|v|\le1),
\]
and extend it smoothly to the constant one outside |v|<3/2, by a
cutoff supported where PSM13 holds. Then
\[
\frac12\le a_n(v)\le2
\tag{PSM14}
\]
for all v,n. The original kernel
a_n(v)|w|^(-1-sigma) is increment-even and belongs to one fixed
ellipticity tuple. This uses scalar spatial dependence of the original
row, not source-receiver symmetry.

For any amplitude rho>0 define on the fixed buffered strip 0<=t<=2
\[
W_{\rho,n}(t,x,v)=1-\rho\widetilde\psi_n(v)+\rho c_0t.
\tag{PSM15}
\]
On |v|<=1 it satisfies the native equation EXACTLY:
\[
T W_{\rho,n}+L_{a_n}W_{\rho,n}
=\rho c_0-\rho a_n L_0\widetilde\psi_n=0.
\tag{PSM16}
\]
It is smooth and bounded on all receivers. Time reversal gives a
classical original-forward solution with zero source on the stated
source region. The horizon [0,1] has the fixed future buffer [1,2].

The global maximum is M_rho(t)=1+rho c_0t. Initial deficits, maximum
growth on [0,1], and the uniform full absolute curvature are bounded
by small fixed multiples of rho b. Thus NET's H=1 prescription can
take its height budget mathcal A=rho b and envelope coefficient
B=rho b. Enlarging harmless universal constants, or decreasing delta
once more, preserves this literal choice. None of these bounds
deteriorates as n grows.

## PSM4. Exact winners and a purely singular spatial occupation

For centers c in I=[0,delta], maximizing
\[
W_{\rho,n}(t,x,v)-\rho b(v-c)^2
\]
is equivalent to minimizing
\[
\widetilde\psi_n(v)+b(v-c)^2.
\]
The base objective without Q_R has the unique global minimizer
beta_n(c), which lies near [0,delta], hence inside [-R,R].
The nonnegative halo vanishes there and cannot create a better
competitor. The actual envelope winner is therefore exactly beta_n(c).
It is independent of x and t.

Start the selected NET paths at x=0. Their literal smooth equations are
\[
x_n'(t,c)=\beta_n(c),\qquad
x_n(t,c)=t\beta_n(c).
\tag{PSM17}
\]
Both input velocities and the paths on [0,1] remain in the classical
source region. They converge uniformly to x(t,c)=t beta(c).

Push unnormalized Lebesgue measure dc on I through beta. On intervals,
the pushforward has mass equal to the increment of Psi; hence
\[
\beta_\#(1_I\,dc)
=d\Psi\big|_{[0,\delta]}
=\delta\,(\text{scale by }\delta)_\#\mu.
\tag{PSM18}
\]
This measure is PURELY singular and has total mass delta. With the
normalized uniform center law dc/delta, the velocity population is
exactly the probability (scale by delta)_#mu. Its mass is carried by
the null Borel set E_delta=delta E.

The limiting spatial-time occupation on 1/2<=t<=1 is therefore
concentrated on
\[
\mathcal N=\{(t,x):1/2\le t\le1,\ x/t\in E_\delta\}.
\tag{PSM19}
\]
Every spatial slice t E_delta is null, so mathcal N has zero
two-dimensional Lebesgue measure. The entire occupation mass, namely
1/2 for the normalized center law, is carried by mathcal N.
There is no positive absolutely continuous submeasure.

Each finite-n center pushforward is smooth and absolutely continuous;
its density is Psi_n' on the corresponding interval. Weak convergence
to the purely singular measure shows that neither an upper UI estimate
nor a positive common Lebesgue-density lower bound can be inferred
uniformly from these one-color budgets.

## PSM5. Literal small confinement can also be retained

If NET's confined field is required, put
\[
F_n=W_{\rho_n,n}-\rho_n\zeta_n\Psi_{\rm conf}(t,x,v),
\]
where Psi_conf is the positive transport-invariant NED confinement,
rho_n decreases to zero, and zeta_n>0 decreases sufficiently fast.
Its native source is O(rho_n zeta_n), and its compact and full-curvature
budgets retain the preceding orders.

On the compact where the relevant winners lie, the normalized
objective has the additional smooth term zeta_n Psi_conf.
For each finite n, Psi_n' has a positive minimum on this compact.
Choose zeta_n smaller than that minimum divided by the local
second-derivative bound for the confinement. The perturbed objective
then remains strictly convex there. The bounded small base potential
and the positive quadratic penalty exclude distant competitors, as
before. Thus the perturbed winner is smooth, unique, and converges
uniformly on the relevant (t,x,c) compact to beta(c).

The resulting literal smooth path ODE has x_n(t,c)->t beta(c)
uniformly: integrate its uniform drift convergence while the paths
remain in the fixed compact. The purely singular limiting occupation
PSM19 is unchanged. The confinement's smallness is selected after n;
no uniform lower Hessian of the unperturbed limiting objective is
asserted.

## PSM6. Scope and remaining target premises

The scalar row was chosen from the actual original generator, so
PSM16 is not a prescribed external bounded source. The buffer is
fixed. The envelope identity and its genuine potential are retained;
no arbitrary monotone drift has been substituted for them.

Nevertheless the fields have oscillation O(rho) as rho tends to zero.
They lack the normalized low anchor zero and high anchor one at a
fixed sharp distance. The equation is asserted on a fixed velocity
source region, not an expanding native region at the same
normalization. These are precisely load-bearing premises of the
unresolved sharp-profile target and must not be supplied silently.

PSM therefore closes only a tempting auxiliary inference: one-color
source cancellation, actual envelope geometry, fixed buffering, and
the NET height/curvature budgets do not force a positive Lebesgue
component of the parameter-path occupation. A common-component proof
for the actual complementary pair must use their shared sharp field,
their coupled source information, or additional geometry beyond those
one-color premises.
