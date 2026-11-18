# A uniform clock obstruction for every bounded-gradient pure-zero binary entropy

**BEC30 v2, 18 November 2026. Author: /root/repository_identity.**

**Status: proved auxiliary obstruction at EVERY strict ellipticity contrast.**
For every symmetric concave binary entropy with exact pure-color zero and finite endpoint slope, a genuine common smooth stable row and finite positive colored priors produce an adverse frozen entropy current with a uniform structural lower bound on its size. The constant is independent of the entropy's shape and derivative bound.

Version 2 improves v1's contrast restriction by averaging a family of periodic tests. Version 1 is preserved at `44d507a531c70ba7588d0ea4c1dc1e336b7e4278`.

This rules out a family of arbitrary-prior frozen estimates whose normalized adverse coefficient tends to zero while the other structural constants stay fixed. It is not a counterexample to the repository's Hölder target. The explicit lower bound is positive but small; it does not alone prove that every possible finite clock exponent below one is impossible.

The starting elasticity question was posed by /root. The first-crossing curvature normalization, averaged periodic current, and common-row finite-prior realization below were derived here. CCO30, `cddd4b77c48e5cdb92a8a57a8a91905744551fdf`, supplies a related finite-prior localization precedent; all needed estimates are stated explicitly.

## 1. Entropy class and exact claim

Let h:[0,1]->[0,infinity) be symmetric and concave, C^1 on the closed interval and smooth on its interior. Assume

\[
 h(0)=h(1)=0,\qquad h(1/2)>0.
 \tag{1}
\]

Its perspective and first variations are

\[
 F(P_0,P_1)=(P_0+P_1)h(u),\qquad
 u={P_1\over P_0+P_1},\qquad E=\int F,
\]
\[
 f_0=h(u)-uh'(u),\qquad
 f_1=h(u)+(1-u)h'(u).
 \tag{2}
\]

These variations are nonnegative and bounded for each h. No common derivative bound over the entropy class is assumed.

Fix d>=1, 0<sigma<2, and ANY

\[
 0<\lambda<\Lambda.
 \tag{3}
\]

Use the original stable normalization

\[
 c_{\rm st}(d,\sigma)
 =\int_{\mathbb R^d}
       {1-\cos w_1\over|w|^{d+\sigma}}\,dw>0.
 \tag{4}
\]

This is finite. The full stable operator has Fourier multiplier
-c_st |k|^sigma on e^{ikv_1}.

At the actual DFG Gaussian covariance of age one, let
kappa=||Gamma^{-1/2}L_s||. There exist finite positive colored priors and ONE common smooth original row q(v,w), independent of w and taking values in [lambda,Lambda], such that

\[
 \boxed{\qquad
 {J_{\rm phys}\over E}
 \le
 -c_{\rm ent}(d,\sigma)
      {(\Lambda-\lambda)^2\over\Lambda+\lambda}\,
        \kappa^\sigma,
 \qquad}
 \tag{5}
\]

where a valid constant after finite-prior approximation is

\[
 c_{\rm ent}(d,\sigma)
 ={c_{\rm st}(d,\sigma)\over
    110592\pi\log8\,[2(\sigma+2)]^{\sigma/2}}>0.
 \tag{6}
\]

The actual backward Gaussian copy term is nonpositive, so (5) holds for the complete physical-plus-copy current as well.

The row and priors may depend on h; (6) does not. The priors can be chosen finitely supported. Every original stable mark is retained.

## 2. First elasticity crossing forces a uniform curvature mass

For 0<u<=1/2 define e(u)=u h'(u)/h(u).
Concavity and the finite endpoint derivative imply h'(0)>0 and e(u)->1 at zero. Symmetry gives e(1/2)=0.

Let u_* be the FIRST point with e(u_*)=1/2. Then

\[
 e(u)>1/2\quad(0<u<u_*),\qquad
 h'(u_*)={h(u_*)\over2u_*}.
 \tag{7}
\]

Write h_*=h(u_*). Integrating h'/h>=1/(2u) gives

\[
 h(u_*/4)\le h_*/2.
\]

The tangent line at u_* has value 5h_*/8 at u_*/4, so its deficit is at least h_*/8. The exact integral remainder yields

\[
 h_*-\frac{3u_*}{4}h'(u_*)-h(u_*/4)
 =\int_{u_*/4}^{u_*}(s-u_*/4)(-h''(s))\,ds.
\]

Therefore

\[
 \boxed{\quad
 \int_{u_*/4}^{u_*}(-h''(s))\,ds\ge {h_*\over6u_*},
 \qquad
 \int_{u_*/4}^{u_*}s(-h''(s))\,ds\ge {h_*\over24}.
 \quad}
 \tag{8}
\]

This integrated bound handles a broad gradual transition as well as a narrow curvature layer. No quantitative modulus for h'' is needed.

## 3. A family of strictly positive periodic profiles

Put

\[
 \Delta=\Lambda-\lambda,\qquad
 \delta={\Delta\over4(\Lambda+\lambda)}\in(0,1/4),
 \qquad b={1\over2},\qquad c={1\over2}-\delta.
 \tag{9}
\]

For a baseline parameter v in [u_*/8,u_*], use the intermediate periodic observed profiles

\[
 P_0=(1-v)(1+b\cos kv_1),\qquad
 P_1=v(1+c\cos kv_1).
 \tag{10}
\]

The use of v as a scalar baseline parameter in Sections 3--4 is separate from the physical velocity vector appearing elsewhere.

Write z=cos(kv_1) and m=b-\delta v. The total profile and posterior are

\[
 P=1+mz,\qquad
 u(z;v)={v(1+cz)\over1+mz}.
 \tag{11}
\]

The posterior decreases strictly with z:

\[
 \partial_z u=-{v(1-v)\delta\over(1+mz)^2}<0.
\]

Its maximum is

\[
 u(-1;v)={v(1/2+\delta)\over1/2+\delta v}
                \le(1+2\delta)v\le {3\over2}u_*.
 \tag{12}
\]

Concavity gives that h(u)/u is nonincreasing for u>0, and symmetry gives that h is increasing up to 1/2. These facts imply h(u)<=3h_*/2 throughout the posterior range. Since the average total density is one,

\[
 E_{\rm per}(v)\le {3\over2}h_*
 \quad\hbox{for every }v\in[u_*/8,u_*].
 \tag{13}
\]

Both profiles in (10) are strictly positive.

## 4. Exact negative current, averaged over baseline parameters

Temporarily assign the first profile rate lambda and the second rate Lambda. Section 6 realizes these rates through a SINGLE common allowed row.

Let

\[
 A_v(z)=\lambda(1-v)b f_0(u(z;v))
                  +\Lambda vc f_1(u(z;v)).
\]

The complete stable frozen current is

\[
 J_{\rm per}(v)
 =-c_{\rm st}k^\sigma\langle zA_v(z)\rangle,
 \tag{14}
\]

where brackets denote normalized period average. Differentiating (2),

\[
 A_v'(z)
 =h''(u)\partial_z u\,
       [\Lambda vc(1-u)-\lambda(1-v)bu].
 \tag{15}
\]

The first two factors have nonnegative product. Let the bracket be B_v(u). Using (11),

\[
 B_v(u)
 ={v(1-v)\over1+mz}
     [\Lambda c(1+bz)-\lambda b(1+cz)].
\]

The expression in square brackets is affine in z and minimized at z=-1. By (9), its minimum is exactly

\[
 \Lambda c(1-b)-\lambda b(1-c)
 ={\Delta\over4}-{(\Lambda+\lambda)\delta\over2}
 ={\Delta\over8}.
\]

Since v<=1/2 and 1+mz<=3/2,

\[
 \boxed{\qquad B_v(u)\ge {v\Delta\over24}
 \quad\hbox{throughout the entire posterior range.}\qquad}
 \tag{16}
\]

Thus A_v' is nonnegative. The arcsine integration-by-parts formula gives

\[
 \langle zA_v(z)\rangle
 ={1\over\pi}\int_{-1}^1\sqrt{1-z^2}\,A_v'(z)\,dz
 ={1\over\pi}\int_{u_{\min}(v)}^{u_{\max}(v)}
       \sqrt{1-z_v(u)^2}\,(-h''(u))B_v(u)\,du.
 \tag{17}
\]

Boundary terms vanish because the first variations are bounded.

Now fix u in [u_*/4,u_*]. For z in [-1/2,-1/4], solve (11) for the baseline v:

\[
 v=v(u,z)
 ={u(1+bz)\over1+(c+u\delta)z}.
 \tag{18}
\]

Its denominator is at least the numerator's linear factor, so v<=u. It is at most one, while 1+bz>=3/4, so v>=3u/4. Consequently every such v lies in [u_*/8,u_*].

Moreover,

\[
 \partial_z v
 ={u\delta(1-u)\over[1+(c+u\delta)z]^2}
 \ge {u\delta\over2}.
\]

Thus the interval I_u of baselines produced by z in [-1/2,-1/4] has length at least u delta/8. On this interval,

\[
 \sqrt{1-z_v(u)^2}\ge1/2.
\]

Average (17) over v in [u_*/8,u_*] with measure dv/v and use Tonelli. Restrict its inner integral to I_u and apply (16):

\[
 \begin{split}
 \int_{u_*/8}^{u_*}
       \langle zA_v(z)\rangle\,{dv\over v}
 &\ge {1\over\pi}
       \int_{u_*/4}^{u_*}
       (-h''(u))\left[
       {1\over2}{\Delta\over24}|I_u|
       \right]du\\
 &\ge {\Delta\delta\over384\pi}
       \int_{u_*/4}^{u_*}u(-h''(u))\,du\\
 &\ge {\Delta\delta h_*\over9216\pi}.
 \end{split}
 \tag{19}
\]

The total baseline measure is log 8. Hence at least one v in that interval satisfies

\[
 -J_{\rm per}(v)
 \ge {c_{\rm st}k^\sigma\Delta\delta h_*
                         \over9216\pi\log8}.
\]

Using (9) and (13),

\[
 \boxed{\qquad
 {J_{\rm per}(v)\over E_{\rm per}(v)}
 \le
 -{c_{\rm st}\over55296\pi\log8}
     {(\Lambda-\lambda)^2\over\Lambda+\lambda}\,k^\sigma.
 \qquad}
 \tag{20}
\]

All constants are independent of the entropy shape. In particular this argument does not require large contrast.

## 5. Actual Gaussian observation and finite Euclidean priors

Fix the baseline v selected in Section 4. Work first at physical time s=0 and age one in DFG's free chart. Its velocity covariance is
Gamma_vv=theta sigma I_d. Choose

\[
 k=(2\theta\sigma)^{-1/2},
 \quad\hbox{so that}\quad
 \Gamma_{vv}k^2/2=1/4.
 \tag{21}
\]

The pre-observation amplitudes

\[
 \beta=b e^{1/4}<1,\qquad \chi=c e^{1/4}<1
\]

are strictly positive and legal.

Let rho_R be the centered Gaussian density on full phase space with covariance R^2I. Define finite strictly positive priors

\[
 d\mu_0^R=(1-v)\rho_R(z)
                    [1+\beta\cos(kv_1)]\,dz,
\qquad
 d\mu_1^R=v\rho_R(z)
                    [1+\chi\cos(kv_1)]\,dz.
 \tag{22}
\]

After the actual Gaussian convolution, their common broad envelope has covariance R^2I+Gamma. Conditional Gaussian integration gives observed frequency
k_R=(I+Gamma/R^2)^{-1}k e_{v_1}
and a damping factor tending to e^{-1/4}. Their observed amplitudes therefore tend to b,c.

Broad Gaussian averages of the bounded continuous periodic risk and first-variation expressions converge to the normalized period averages. Thus E_R tends to E_per.

The complete stable currents converge in L1. For a broad Gaussian P_R and bounded frequencies k_R, the paired product identity gives a commutator bound by a constant times

\[
 \int_{\mathbb R^d}
 \left[
 \min(C|w|^2/R^2,4)
 +\min(C_k|w|,1)\min(C|w|/R,2)
 \right]{dw\over|w|^{d+\sigma}}.
 \tag{23}
\]

It tends to zero for every 0<sigma<2. The second term is
O(R^{-sigma}) below order one,
O(log R/R) at order one, and
O(R^{-1}+R^{-sigma}) above order one.
The first is O(R^{-sigma}).

Consequently each constant-rate current converges in L1 to the corresponding Fourier eigenvalue expression in (14). The first variations of this fixed h are bounded, so these complete-mark limits pass through their entropy pairings.

The periodic profiles were only a way to compute this finite-prior limit. No infinite-mass periodic law is used as an actual member of the theorem's class.

## 6. One common smooth row, including every original mark

The two effective rates can be realized by a SINGLE row. For mesh eta>0, push the velocity coordinate v_1 of color 0 to the nearest point of eta Z, and that of color 1 to the nearest point of eta(Z+1/2). Leave the other phase coordinates unchanged. Let mu_{0,R,eta},mu_{1,R,eta} be the two resulting finite measures. Their masses are unchanged and every displacement is at most eta.

Use the ONE common smooth row

\[
 \boxed{\quad
 q_\eta(v,w)=
 \lambda+(\Lambda-\lambda)\sin^2(\pi v_1/\eta).
 \quad}
 \tag{24}
\]

It is independent of w, hence increment-even, and belongs to [lambda,Lambda]. It equals lambda on the entire color-0 sending support and Lambda on the entire color-1 sending support.

At this initial instant its actual observed physical currents are exactly

\[
 \dot P_{0,R,\eta}
   =\lambda{\cal L}(G_\Gamma*\mu_{0,R,\eta}),\qquad
 \dot P_{1,R,\eta}
   =\Lambda{\cal L}(G_\Gamma*\mu_{1,R,\eta}).
 \tag{25}
\]

Both colors follow the SAME state-dependent equation. After time zero, (24) continues to govern them unchanged; no future color-specific rate is prescribed.

Gaussian convolution, its covariance derivatives, and its complete stable generator are translation-continuous in L1. Bounded quantization displacement therefore makes the currents in (25) converge in L1 to those of Section 5. The observed densities converge locally uniformly, and the bounded continuous first variations of the fixed C^1 entropy let the pairings pass to the limit.

A genuine conservative original law exists explicitly: time-change an isotropic symmetric stable velocity process by the strictly positive bounded activity c_eta(v)=q_eta(v,w), then set X_t=X_0+int_0^t V_s ds. Its velocity generator is c_eta(v)L_sigma. Thus (25) is an actual-law initial current, not just an assignment of formal density derivatives.

Choose R large and then eta small so that the strict ratio in (20) is retained with at most a factor-two loss. If finitely supported priors are desired, first truncate (22) to a large compact phase box and quantize the remaining coordinates too. Bounded first variations and the same Gaussian/full-generator L1 continuity preserve the strict inequality.

Every original stable mark is retained in (23)--(25). There is no physical tail cutoff and no independent replacement continuation.

## 7. Actual backward covariance copy and kappa scaling

For a nonnegative concave homogeneous risk, an additional common Gaussian observation cannot decrease the integrated risk. The actual backward covariance derivative is negative semidefinite, so its contribution satisfies

\[
 C_{\rm copy}\le0.
 \tag{26}
\]

With bounded first variations, this is an ordinary first-variation pairing at the same priors. It is also the negative of the corresponding nonnegative heat Fisher form. Therefore adding the actual copy term strengthens the adverse current estimate already obtained.

At DFG age one,

\[
 \kappa^2={1+2/\sigma\over\theta},\qquad
 \Gamma_{vv}\kappa^2=\sigma+2.
\]

The frequency (21) therefore satisfies

\[
 k^\sigma={\kappa^\sigma\over[2(\sigma+2)]^{\sigma/2}}.
 \tag{27}
\]

Together with (20) and the factor-two finite-prior margin, this proves (5)--(6). Kinetic scaling gives the same normalized statement at another positive age, with kappa^sigma proportional to the usual inverse age.

## 8. Exact consequence and exact limits

Suppose a family of entropies in this class satisfied, for EVERY finite colored prior and original row in the fixed ellipticity class,

\[
 J_{\rm phys}\ge
 c_0\kappa^{\sigma-2}V-a_*C_0\kappa^\sigma E,
 \qquad V\ge0,
 \tag{28}
\]

with c_0,C_0 fixed structurally while a_* could tend to zero. The countertest forces

\[
 \boxed{\qquad
 a_*C_0\ge c_{\rm ent}(d,\sigma)
               {(\Lambda-\lambda)^2\over\Lambda+\lambda}>0.
 \qquad}
 \tag{29}
\]

Thus a vanishing-error arbitrary-prior theorem of that form is impossible at every strict contrast. Changing the derivative bound, spreading the transition across many scales, or smoothing a cap does not remove this obstruction.

The raw geometric entropy lies outside this class: its endpoint derivative is infinite and its pure-tail elasticity tends to p rather than one.

Two limits are essential:

1. This does not rule out a field-dependent estimate restricted to genuine sharp-sequence height populations, or an extra error actually paid by their native law.
2. The constant in (6) is small. The positive lower bound (29) alone does not prove that every possible finite frozen clock exponent must be at least one. A contradiction to the full quantitative CET hypothesis would require an additional comparison with its retained-Fisher and covariance constants.

The result is a structural obstruction to a universal proof mechanism, not a target-level counterexample.

## Version record

Version 1, `44d507a531c70ba7588d0ea4c1dc1e336b7e4278`, proved a shape-uniform bound at contrast at least 200 using one fixed periodic profile. Version 2 averages the baseline parameter and obtains the contrast deficit
(\Lambda-\lambda)^2/(\Lambda+\lambda)
for every strict contrast. The first-crossing argument and the common-row finite-prior realization are retained, with a larger legal modulation frequency.
