# Weighted annular emission gives a spatial pair-energy bound

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: complete auxiliary candidate, author-checked. A whole independent
review is requested. This is a one-scale actual-law statement. It gives a
quantitative positive spatial correlation dimension in one dimension; it
does not establish projected uniform integrability or the original Holder
theorem.

Dependencies are the actual-annular counting AEB1--4, frozen
`94dc58c677f4bcdb9c5a8521723debe0fb82a8c2`; the joint weighted center JOC,
frozen `7b25f6ba0fcc2b792e0ab3db79710a84a4f61558`; and its anchor-only stopped
continuation SCE1--3, frozen `f6d4762c467ba7ad8d475da0f179fc1f2c70845e`.
The pair-dispersion input is stated explicitly. FDC supplies it in d=1,
sigma<=1; the quadratic two-copy identity supplies it for sigma>1 under
first-large-jump killing, as explained in WES4. No joint-root selection
across different scales enters the argument.

## WES1. The actual-law setting and the dispersion input

Work first in d=1. Let mu_t be the unnormalized surviving law of an actual
kinetic process on [0,T], with dX=V dt and an increment-even stable-type
compensator between lambda and Lambda. One may kill at the first jump larger
than a fixed R_*, or additionally at bounded nonnegative hazard q<=Q.
All fields M,Z,F,m_delta,D_(p,delta) use this same globally defined reference
law with only the stated bounded-hazard or first-large-jump killing. No
arbitrary boundary killing measure is inserted in their weak equations.
For an interior application only the receiving path may be additionally
domain-stopped, with the AEB collars ensuring that its retained windows
stay in the domain; the reference fields still come from the global law.
Assume bounded initial velocities. Existence of the
actual process and the common-time smooth-test chain rule are hypotheses,
as in the cited actual-law notes.

Fix a joint-weight exponent a with 1/2<a<(1+sigma)/2. Normalization of the
spatial kernel is immaterial; use

\[
 \phi_\delta(z)=\delta^{-1}(1+z^2/\delta^2)^{-a},\qquad
 W(z,U)=\delta^{-1}(1+z^2/\delta^2+U^2/r^2)^{-a}.
\]

Write

\[
 m_\delta(t,x)=\int\phi_\delta(x-y)d\mu_t(y,w),\qquad
 D_{p,\delta}(t,x,v)=
 \int\phi_\delta(x-y)|v-w|^p d\mu_t(y,w).
 \tag{WES1.1}
\]

Assume for some 1<p<=2 with p<1+sigma that

\[
 B_p(T):=\int_0^T\int D_{p,\delta}(t,x,v)d\mu_t(x,v)dt\le B,
 \tag{WES1.2}
\]

uniformly in delta. The coercive emission estimate below itself uses only
p>0; the range 1<p<=2 is convenient for the currently proved inputs and
for absorbing the final time layer.

Choose delta=L r^(1+sigma), with L the fixed sufficiently large JOC/SCE
constant, 0<r<=r_0, and 2r_0<R_* when first-large-jump killing is used.
All small core and clock parameters are fixed once and for all, independently
of r, delta, the law, and the measurable kernel coefficients.

## WES2. Small pair dispersion produces a strong labelled anchor

There is a structural number theta>0 such that every state with m_delta>0
and

\[
 D_{p,\delta}(t,x,v)\le\theta r^p m_\delta(t,x)
 \tag{WES2.1}
\]

admits the SCE strong root b near its actual velocity v, with

\[
 |b-v|\le\eta r,\qquad F(t,x,b)=0,\qquad
 {Z(t,x,b)\over M(t,x,b)}\ge1-\theta_1,
 \qquad M(t,x,b)\ge c_M m_\delta(t,x).
 \tag{WES2.2}
\]

Here F is the whole-product odd score from JOC, eta is the fixed AEB
tracking allowance, and theta_1 is the stronger SCE fraction threshold.
The root is the unique local root in the prescribed small ball around v,
and this is a fixed predictable selection rule at anchor states.

To prove this, first choose a very small source radius gamma_s and source
outside fraction epsilon_s. Markov's inequality applied to WES2.1 gives
raw phi_delta-posterior mass at least 1-theta gamma_s^(-p) in
|w-v|<=gamma_s r. Also

\[
 0\le m_\delta-M(t,x,v)
 \le C r^{-p}D_{p,\delta}(t,x,v),
 \tag{WES2.3}
\]

because 1-(1+s^2)^(-a)<=C min(s^2,1)<=C|s|^p for p<=2. Consequently the
W-posterior at v has an arbitrarily narrow, arbitrarily nearly total core
when theta is small. JOC3 supplies a root b with
|b-v|<=C(gamma_s+epsilon_s)r. First choose gamma_s,epsilon_s so this is
less than eta r and so the recentered core lies in a sufficiently small
ball; then choose theta to achieve these source parameters. The bound
|grad_b log W|<=C/r compares M at b and v. The compact bump satisfies
1-psi(U/r)<=C|U/r|^2 near zero and is bounded by one elsewhere, so the
recentered fraction Z/M is at least 1-theta_1 after making the source
parameters still smaller. This proves WES2.2 with fixed c_M>0.

Smooth dependence on (t,x,b) and local uniqueness make the root selection
Borel on its eligible states; using predictable versions at pre-jump
states gives the selection needed by compensation. No maximum over distant
weighted velocity clusters is taken.

## WES3. Weighted compensation and the new coercive inequality

Let h=epsilon_time r^sigma be the fixed SCE window. At every annular jump
s<=T-h whose pre-jump state satisfies WES2.1, start the labelled root of
WES2.2 and give that anchor the nonnegative predictable weight

\[
 A_s=m_\delta(s,X_s).
\]

The smoothed law is continuous in time in its common-time version, X is
continuous, and A_s is determined before the annular mark. Its deterministic
bound A_s<=delta^(-1) justifies compensation without an integrability
approximation; truncation would give the same conclusion.

Use the actual good window from SCE, retaining every later actual jump.
Conditioning after each anchor, before compensation of the predictable
anchor count, yields

\[
 \mathbb E\sum_s A_s\int_s^{s+h}\mathbf1_{G_s(t)}dt
 \ge c_0\lambda\epsilon_{\rm time}
 \int_0^{T-h}\int m_\delta\mathbf1_{\{D_{p,\delta}
                 \le\theta r^p m_\delta\}}d\mu_tdt.
 \tag{WES3.1}
\]

For any retained receiving time, SCE gives a continued same-branch center
b_t such that

\[
 |V_t-b_t|\ge(1-3\eta)r,\quad
 M(t,X_t,b_t)\ge c A_s,\quad
 \int_{|w-b_t|\le\gamma r}W(X_t-y,w-b_t)d\mu_t(y,w)
       \ge(1-\epsilon_0)M(t,X_t,b_t).
\]

Choose gamma<(1-3eta)/2. Since phi_delta(z)>=W(z,U) pointwise, these
relations directly imply

\[
 D_{p,\delta}(t,X_t,V_t)
 \ge c r^p M(t,X_t,b_t)\ge c r^p A_s.
 \tag{WES3.2}
\]

This is the crucial receiver charge. It does not compare current roots
centered at V_t and b_t, and it does not assume that a current high-density
state selects the old root.

At this fixed scale and observation time at most one anchor contributes:
a later annular jump would violate the earlier window's no-large-jump
condition. Hence WES3.2 can be summed pathwise without any multiplicity:

\[
 \sum_{s:t\in[s,s+h]}A_s\mathbf1_{G_s(t)}
 \le C r^{-p}D_{p,\delta}(t,X_t,V_t)
 \quad\hbox{on surviving paths}.
 \tag{WES3.3}
\]

Integrating and using WES3.1 proves

\[
 \int_0^{T-h}\int m_\delta
       \mathbf1_{\{D_{p,\delta}\le\theta r^p m_\delta\}}d\mu_tdt
 \le C r^{-p}B_p(T).
 \tag{WES3.4}
\]

On the complementary source states,
m_delta<theta^(-1)r^(-p)D_(p,delta), so they obey the same bound directly.
The last time layer costs at most h delta^(-1), because mu_t has mass at
most one and phi_delta<=delta^(-1). We obtain the precise inequality

\[
 \boxed{\quad
 \int_0^T\iint\phi_\delta(x-y)d\mu_t(x,v)d\mu_t(y,w)dt
 \le C r^{-p}B_p(T)+\epsilon_{\rm time}r^\sigma\delta^{-1}.
 \quad}
 \tag{WES3.5}
\]

If T<h, the same inequality follows solely from the last-layer bound;
the first integral over [0,T-h] is interpreted as empty. Since
delta=Lr^(1+sigma), the last term is C r^(-1), absorbed by C r^(-p)
when p>1 and r<=r_0<=1. Under WES1.2,

\[
 \int_0^T\iint\phi_\delta(x-y)d\mu_t(x,v)d\mu_t(y,w)dt
 \le C(B+1)\delta^{-p/(1+\sigma)}.
 \tag{WES3.6}
\]

Constants may depend on fixed T,R_*,R_0 and the structural parameters of
the auxiliary setting. Their uniformity does not require any regularity
of the base kernel coefficients or any independent baseline convolution.

## WES4. Existing dispersion inputs and precise concentration consequences

For 0<sigma<=1, FDC2--3 supply WES1.2 with p=1+beta<1+sigma, provided
0<beta<sigma and sigma-beta is below the velocity-slab occupation exponent.
This includes the full actual law and its surviving sublaws. The FDC file
is `fractional_dispersion_core_transfer_20261025.md`, frozen
`4935fbb17dbd82daf7f7bf61d6c0ac31c3d2d4de`.

For 1<sigma<2, p=2<1+sigma suffices. For the first-large-jump killed law,
the exact two-copy quadratic interaction in MSC4 bounds WES1.2 using its
uniform surviving first moments and the bounded killing term. The moments
and source are justified in AEK; no full stable second moment is required.
Thus the spatial conclusion is available in every sigma in (0,2), in d=1,
within these stated actual-law scopes. This statement retains the input
process/chain-rule assumptions; it is not a construction of the limiting
martingale process required by a complete PDE proof.

Set alpha=1-p/(1+sigma)>0. Since phi_delta>=c/delta on |x-y|<=delta,
WES3.6 implies

\[
 \int_0^T (\mu_t\otimes\mu_t)\{|x-y|\le\delta\}\,dt
 \le C(B+1)\delta^\alpha.
 \tag{WES4.1}
\]

In particular, for every 0<q<alpha, layer cake gives the spatial Riesz
energy bound

\[
 \int_0^T\iint \min(1,|x-y|)^{-q}
           d\mu_t(x,v)d\mu_t(y,w)dt\le C_q(B+1).
 \tag{WES4.2}
\]

Here the value at x=y is +infinity; WES4.1 first shows that the diagonal
has zero product occupation, and the usual monotone truncations justify
the formula. Therefore the projected spatial marginal has no atoms for
almost every time. Also Markov's inequality yields

\[
 \int_0^T\int\mathbf1_{\{m_\delta\ge H\}}d\mu_tdt
 \le {C(B+1)\over H\delta^{p/(1+\sigma)}}.
 \tag{WES4.3}
\]

These bounds are uniform over the coefficient class, but their density
threshold remains scale dependent. A singular spatial measure can have
positive correlation dimension. Neither WES4.1 nor WES4.2 implies absolute
continuity or projected spacetime uniform integrability. The unresolved
step is a legitimate multiscale or rescaled mechanism that improves this
one-scale concentration estimate to the one-threshold projected escape
needed for the original Holder target.
