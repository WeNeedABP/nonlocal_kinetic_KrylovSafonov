# The sublinear overlap identity at an entire finite jump

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: FJL.
Status: **exact same-mark identity and global nonlinear sign; full-flow alignment open**.
Independent audit requested.

The small-power linear coefficient potential has a nonlocal sign
identity that does not require a small jump or a Taylor approximation.
The identity is aligned to the SAME auxiliary mark. Integrating bounded
mark-labelled potentials against the infinite stable mark mass, or
replacing their separate auxiliary derivatives by a common oblique
flow, is not justified by the identity.

## 1. Definitions at one source and one receiving point

Choose a0,a1>0, put p=a0+a1<1, and define

\[
R(P_0,P_1)=P_0^{a_0}P_1^{a_1},\qquad P_i>0.
\tag{FJL1}
\]

At the fixed observation take positive linear coefficient densities
\(N_i=q_iP_i\), with \(\lambda\le q_i\le\Lambda\). For a receiving
pair \(P_i'\), set

\[
x_i=P_i'/P_i,\quad r(x)=x_0^{a_0}x_1^{a_1},\quad
c=a_0q_0+a_1q_1.
\tag{FJL2}
\]

The weighted gradient-Bregman remainder is

\[
\begin{aligned}
\mathfrak B(P,P';N)
&=\sum_iN_i\left\{R_i(P')-R_i(P)
-\sum_kR_{ik}(P)(P_k'-P_k)\right\}\\
&=R(P)\,B_q(x),
\end{aligned}
\tag{FJL3}
\]
where a direct differentiation gives

\[
B_q(x)=r(x)\sum_i\frac{a_iq_i}{x_i}
+\sum_i a_i(q_i-c)x_i-(2-p)c.
\tag{FJL4}
\]

These are source coefficients. No coefficient is moved to the receiving
point in FJL3--4.

## 2. Global positivity in logarithmic variables

Suppose

\[
p\Lambda<\lambda.
\tag{FJL5}
\]

Write yi=log xi, m=a0y0+a1y1, and H(s)=exp(s)-1-s. Then

\[
\boxed{\quad
B_q(e^y)=\sum_i a_iq_i H(m-y_i)
+\sum_i a_i(q_i-c)H(y_i).
\quad}
\tag{FJL6}
\]

Indeed the constant terms sum to (2-p)c, and the linear terms cancel
because \(\sum_i a_iq_i(m-y_i)
+\sum_i a_i(q_i-c)y_i=0\). Each coefficient in FJL6 is nonnegative,
and \(q_i-c\ge\lambda-p\Lambda\). It follows that

\[
B_q(x)\ge(\lambda-p\Lambda)
\sum_i a_i(x_i-1-\log x_i)\ge0.
\tag{FJL7}
\]

This proof is global in x_i. It does not assume comparable source and
receiving densities, bounded log odds, or infinitesimal increments.

The ordinary concavity remainder of the overlap is

\[
D_R(P,P')=R(P)+\sum_iR_i(P)(P_i'-P_i)-R(P')
=R(P)\{1-p+\sum_i a_ix_i-r(x)\}\ge0.
\tag{FJL8}
\]

Since \(r(x)=\exp(\sum_i a_i\log x_i)
\ge1+\sum_i a_i\log x_i\), FJL7 strengthens to

\[
\mathfrak B(P,P';N)
\ge(\lambda-p\Lambda)D_R(P,P').
\tag{FJL9}
\]

The non-strict condition pLambda<=lambda still gives nonnegativity;
strictness is needed for the displayed positive coercive coefficient.

## 3. The exact aligned auxiliary derivative

Fix one phase increment e, which may be a vertical or an oblique
increment. Let

\[
J_ef(z)=\tfrac12\{f(z+e)+f(z-e)-2f(z)\}.
\tag{FJL10}
\]

Suppose P_i and N_i evolve by the SAME auxiliary equation
\(\partial_\eta(P_i,N_i)=J_e(P_i,N_i)\). The bounded-ratio premise
\(\lambda P_i\le N_i\le\Lambda P_i\) is preserved by this common
positive flow. Define

\[
E=\int R(P),\qquad
L=\int\sum_iN_iR_i(P)=\int R(P)c,
\qquad
J_{\rm phys}=\int\sum_iR_i(P)J_eN_i.
\tag{FJL11}
\]

The current J_phys is the physical coefficient action at this mark;
it is an actual time derivative of E only when that action is the
physical evolution being considered. Whenever the displayed integrals
and differentiations are legal, self-adjointness of J_e gives

\[
2J_{\rm phys}-\partial_\eta L
=\frac12\int\sum_{\pm}
\mathfrak B(P(z),P(z\pm e);N(z)).
\tag{FJL12}
\]

For completeness,
\(\partial_\eta L=J_{\rm phys}
+\int\sum_{ik}N_iR_{ik}J_eP_k\), while
\(J_{\rm phys}=\int\sum_iN_iJ_e(R_i(P))\).
Subtracting proves FJL12 with every factor 1/2 retained.

The same translation identity and concavity give

\[
\partial_\eta E
=\frac12\int\sum_{\pm}D_R(P(z),P(z\pm e))\ge0.
\tag{FJL13}
\]

Thus

\[
\boxed{\quad
(\lambda-p\Lambda)\partial_\eta E
\le2J_{\rm phys}-\partial_\eta L.
\quad}
\tag{FJL14}
\]

The bounded linear potential satisfies
\(p\lambda E\le L\le p\Lambda E\). The small p in this size bound is
not obtained by dropping a term in FJL12.

The pointwise identity FJL6 is independent of integrability. Integral
identities may first be read with finite jump measures and sufficiently
decaying positive data, or on a periodic finite-volume domain. Passing
to the actual full-space stable setting requires its stated integrals,
weights, boundaries and limits; periodic data are not a target example.

## 4. What a spatial weight adds exactly

Let omega be a positive fixed output weight. Define E_omega, L_omega,
and J_phys,omega by inserting omega into FJL11. Then the exact identity
is

\[
\begin{aligned}
2J_{{\rm phys},\omega}-\partial_\eta L_\omega
={}&\frac12\int\sum_\pm\omega(z)
\mathfrak B(P(z),P(z\pm e);N(z))\\
&+\frac12\int\sum_\pm[\omega(z\pm e)-\omega(z)]
\sum_iN_i(z)R_i(P(z\pm e)).
\end{aligned}
\tag{FJL15}
\]

This follows by moving J_e from N_i onto omega R_i. The second line
is the full weight correction; it has no general sign. A local
bounded-score weight estimate does not automatically control its
integral over arbitrarily large stable marks. In particular a rapidly
decaying probability reference can have large translation ratios.
No full-tail weighted estimate is claimed in FJL15.

## 5. The precise common-flow obstruction

For the unrestricted row q(z,w), there is a DIFFERENT linear label
\(N_{i,w}=(q_w\mu_i)*k\) for each mark w. FJL12 can be applied at one
w if the auxiliary derivative is the matching J_(0,w) derivative of
both P_i and N_(i,w). It does not follow that

\[
\int\partial_{\eta_w}L_w\,\nu(dw)
\]

is the derivative of a bounded potential along one chosen auxiliary
flow. Indeed, each \(L_w\) is of size pE, and the unweighted stable
mark mass is infinite near zero. Also an auxiliary oblique or full
stable generator differentiates every label in additional mark
directions, producing mixed-mark terms rather than FJL12 alone.

There is a useful proper-class distinction. If the original row
factorizes as q(z,w)=a(z) times ONE fixed translation-invariant
symmetric Lévy kernel, then the same N_i serves all marks. Subject
to the required integrability/weight limits, one may sum FJL12 using
that same kernel as the auxiliary generator, and the potential L
stays finite. This is an auxiliary identity for that factorized
class; kinetic transport and its actual observation flow remain to be
handled. No factorization is assumed in the target.

For a finite-core approximation with a finite residual mark measure,
the naive summed potential is finite but its upper size contains that
residual rate. If the core radius tends to zero, this rate need not
stay structural. Choosing p after that diverging rate changes the
native fine-face limit and cannot be silently substituted for a fixed
structural exponent.

## 6. Connection to the current routes

FJL is the nonlocal counterpart of the scalar small-power third-order
sign in SLP, `sublinear_overlap_linear_tensor_potential.md`, blob
`7879700e381e7b3ac2a2572ad3c697e79888163c`. The pointwise logarithmic
rewrite was independently derived in parallel by
/root/coefficient_potential; this note owns the same-mark full-jump
identity and its explicit weight correction.

TSA, `two_slope_stable_auxiliary_flow_and_energy_interface.md`, blob
`9699019619216ac1234683dba9e260eced823696`, supplies a positive full
physical commutator and a positive auxiliary jump flow. It does not
yet align each vertical q_w-labelled derivative in FJL12 with that
common flow. FJL9 supplies the nonlinear sign at an aligned mark, not
the missing source/prior/mark alignment.

The next executable task is a finite bounded common potential whose
derivative retains FJL12 over all original marks, or a justified
cutoff/outer cancellation for that linear potential. The exact target
remains unresolved.
