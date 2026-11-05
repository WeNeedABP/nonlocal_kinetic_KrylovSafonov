# A canonical same-clock projected occupation overlap reduction

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: complete auxiliary reduction, author checked; independent review requested.
This is a conditional criterion for resolving the exact target, not a proof
of the missing uniform overlap bound.

Inputs: same_time_sharp_failure_profiles_20261027a.md (STF);
weighted_characteristic_pair_envelope_20261027a.md (WCE);
near_extremal_parabolic_contact_projected_separation_20261027a.md (NPC);
weighted_extrema_backward_range_20261027a.md (WCR);
two_sided_classical_viscosity_approximation_20261027a.md and its
receiving-compact addendum (TVA/TRC);
sharp_anchor_clipping_first_jump_overlap_20261027a.md (SAC);
projected_hitting.md, PH2. All input statements are used in their
explicitly indicated scope below.

## CSO1. Precise contrapositive statement

Fix \(d\geq1\), \(0<\sigma<2\), and \(0<\lambda\leq\Lambda\).
Throughout this note the PHYSICAL jump density satisfies

\[
 \lambda |j|^{-d-\sigma}\leq K(t,x,v,j)
                  \leq\Lambda |j|^{-d-\sigma},\qquad K(z,j)=K(z,-j).
                                                               \tag{CSO1.1}
\]

Suppose the original structural interior Holder assertion has no
positive exponent at these fixed parameters. There then exist
\(\alpha_n\downarrow0\), structural constants \(C_*,c_*,V_*,L_*,m_*,C>0\),
one bounded absolutely continuous probability density \(\varrho\) on
a fixed full-dimensional velocity annulus \(A_0\), and one fixed
nonzero finite even density \(J\), such that the following holds.

For every \(n\) there are two positions \(x_n^-,x_n^+\) with

\[
 |x_n^\pm|\leq C_*,\qquad
             c_*\leq|x_n^+-x_n^-|\leq2C_*,                    \tag{CSO1.2}
\]

and ONE actual Markov kernel \(K_n\) of the form (CSO1.1), with a
constant stable baseline and a finite-intensity adaptive remainder.
The same kernel is used for both starting laws. The residual
kernel \(K_n^{\rm res}=K_n-J\) is increment even and satisfies

\[
 {\lambda\over2}|j|^{-d-\sigma}\leq K_n^{\rm res}(z,j)
                       \leq\Lambda|j|^{-d-\sigma}.             \tag{CSO1.3}
\]

Both residual processes start at the same physical time \(0\), with

\[
       X_0=x_n^\pm,\qquad V_0\sim\varrho(v)\,dv,                \tag{CSO1.4}
\]

and are stopped at exit \(\eta\) from the same fixed phase domain

\[
                   D=B_{L_*}^x\times B_{V_*}^v.
\]

Their backward physical-time drift is \(dX_s=-V_s\,ds\).
Put \(q_J=\int J\), choose the fixed horizon \(T=1\), and define
measures on the SAME physical observation space
\(\mathcal O=(-1,0)\times B_{L_*}\) by

\[
 \nu_n^\pm(B)=
 \mathbb E_{n,\pm}^{\rm res}
    \int_0^{1\wedge\eta}e^{-q_Js}
                    {\bf1}_B(-s,X_s)\,ds .
                                                               \tag{CSO1.5}
\]

Then

\[
        \nu_n^\pm(\mathcal O)\geq m_*,
 \qquad
        (\nu_n^-\wedge\nu_n^+)(\mathcal O)\leq C\alpha_n
                                                 \longrightarrow0.       \tag{CSO1.6}
\]

For finite positive measures, the wedge denotes their measure-theoretic
common part: relative to any common dominating measure, take the
pointwise minimum of their densities. No density with respect to
Lebesgue measure is asserted or needed.

All fixed constants, the domain, the horizon, \(\varrho\), and \(J\)
depend only on the stated structural parameters and the fixed small
upper exponent chosen below. The kernels and the starting positions may
vary with \(n\). The phrase full-dimensional velocity law means a genuine
\(d\)-dimensional density on an annulus, not positivity on every velocity
in \(\mathbb R^d\).

Consequently, a uniform lower bound

\[
                (\nu^-\wedge\nu^+)(\mathcal O)\geq\kappa_*>0    \tag{CSO1.7}
\]

for this class of same-clock residual laws, uniformly over the admitted
kernels and starting pairs, would prove that some positive structural
Holder exponent exists at these fixed parameters. The exponent itself
is not quantified by this contradiction reduction.

## CSO2. A same-time weighted extremizer gives pure initial fibres

Choose once and for all

\[
 0<\alpha_0<{\min(1,\sigma)\over4},\qquad
 q={\min(1,\sigma)\over2}.
\]

By STF, failure of every positive target exponent supplies, for every
sufficiently small \(\alpha\), a continuous ancient homogeneous viscosity
Pucci sandwich \(u_\alpha\), with sharp same-time seminorm one:

\[
 |u_\alpha(t,x,v)-u_\alpha(t,y,w)|
 \leq\bigl(|v-w|^8+|x-y|^{8/(1+\sigma)}\bigr)^{\alpha/8},
                                                               \tag{CSO2.1}
\]

and an attained normalized same-time gap one. Its temporal modulus is
used for continuity and compactness, without a sharp constant-one
claim at unequal times.

Apply WCE with lag \(\tau=0\). Its weighted maximum is attained at
\((\widehat t,\widehat x,\widehat y,\widehat v,\widehat w)\) in one
structural compact, independent of \(u_\alpha\) and \(\alpha\).
Write \(M=M_\alpha\in[1,1+C\alpha]\). The exact global comparison is

\[
 u_\alpha(t,x,v)-u_\alpha(t,y,w)
               \leq M[1+\alpha\Psi(t,x,y,v,w)],                 \tag{CSO2.2}
\]

with equality at the weighted maximizer; \(\Psi\) is WCE's smooth
characteristic confinement. In particular the actual endpoint gap is
at least one. At the associated envelope contact \(F=0\), the constant
upper test \(0\) has a fixed velocity neighborhood. The supporting
test for the original pair difference is \(M(1+\alpha\Psi)\).
Its first and second velocity jets are \(O(\alpha)\) on a fixed ball,
and its pair transport is \(2\alpha M\widehat t=O(\alpha)\).
Thus NPC's controlled-contact hypotheses hold with structural constants.
If its displayed factor \(c\geq2\) is desired literally, multiply the
maximized expression and its test by two; the original supporting
function is unchanged.

Although NPC1 is written with a full sharp spacetime modulus, its
\(\tau=0\) proof uses sharpness only in comparisons of two receivers at
the same physical time. Thus (CSO2.1) supplies exactly every modulus
estimate used in NPC2--NPC4. No sharp temporal modulus is imported.

Let \(C_*\geq2\) contain the weighted maximizing phase coordinates and
time. Increase it if necessary. Fix, independently of \(\alpha\),

\[
 A_0=\{a:4C_*<|a|<8C_*\},\qquad
                  \varrho(a)=|A_0|^{-1}{\bf1}_{A_0}(a).
\]

A smooth fixed probability density supported in this same annulus could
also be used. NPC's compensated stable absolute integrals and its
\(O(\alpha)\) compensating slopes give

\[
 \begin{split}
 &\int\varrho(a)
  |u_\alpha(\widehat t,\widehat x,a)
            -u_\alpha(\widehat t,\widehat x,\widehat v)|\,da\\
 &\quad+
 \int\varrho(a)
  |u_\alpha(\widehat t,\widehat y,a)
            -u_\alpha(\widehat t,\widehat y,\widehat w)|\,da
                      \leq C\alpha.                           \tag{CSO2.3}
 \end{split}
\]

Indeed all increments \(a-\widehat v,a-\widehat w\) lie in one fixed
annulus away from zero, where the stable weight is bounded below.
This is genuine purity for one common absolute receiving-velocity law.

The actual gap is at least one, so (CSO2.3) and (CSO2.1) give

\[
 1-C\alpha
 \leq\int\varrho(a)
   [u_\alpha(\widehat t,\widehat x,a)
                -u_\alpha(\widehat t,\widehat y,a)]\,da
 \leq|\widehat x-\widehat y|^{\alpha/(1+\sigma)}.                \tag{CSO2.4}
\]

For \(C\alpha\leq1/2\), logarithms yield
\(|\widehat x-\widehat y|\geq e^{-2C(1+\sigma)}\) whenever the
distance is at most one. Together with the structural compact, this
proves (CSO1.2). In particular, the separation is purely spatial;
there is no remaining time lag.

## CSO3. One bounded classical function and one kernel for both starts

Use WCR's fixed levels \(\widehat h,\widehat\ell\) and
\(\Gamma=M(\widehat h-\widehat\ell)\in[1,1+C\alpha]\). Set

\[
             f_\alpha={u_\alpha-M\widehat\ell\over\Gamma}.
\]

On every prescribed fixed backward strip, WCR gives the global range

\[
 -C\alpha(1+|x|^q+|v|^q)
       \leq f_\alpha(t,x,v)
       \leq1+C\alpha(1+|x|^q+|v|^q).                           \tag{CSO3.1}
\]

At the two maximizing phase points, the high value is at least one
and the low value is at most zero, with overshoots \(O(\alpha)\).
Equation (CSO2.3) therefore implies

\[
 \int\varrho f_\alpha(\widehat t,\widehat y,a)\,da\leq C\alpha,
 \qquad
 \int\varrho[1-f_\alpha(\widehat t,\widehat x,a)]\,da\leq C\alpha. \tag{CSO3.2}
\]

The functions in these inequalities are not yet nonnegative; the next
single affine normalization makes them so, at an \(O(\alpha)\) cost.

First fix the domain constants in CSO4 and a slightly larger spatial
equation neighborhood. Use WCR on a time strip extending at least two
units before \(\widehat t\). Choose one large FIXED clipping radius \(R\)
containing \(B_{V_*}\), \(A_0\), and the testing annulus in CSO4, with a
fixed margin. WCR4 clips \(f_\alpha\) to
\([-a_R,1+a_R]\), \(a_R=K\alpha R^q\), without changing it on the required
equation neighborhood or either initial receiving compact. The clipped
sandwich source is at most \(C\alpha R^{q-\sigma}\). Once \(R\) is
fixed, both this source and the range debit are \(O(\alpha)\), uniformly
in the profile.

Move BOTH proposed starting points to one common time
\(t_\alpha=\widehat t-\delta_\alpha<0\), with
\(0<\delta_\alpha<1/4\), chosen by continuity so that the two initial
velocity averages in (CSO3.2) change by at most \(\alpha^2\).
Uniform continuity on the two compact initial fibres justifies the
choice. No structural lower bound on \(\delta_\alpha\), and no
uniform temporal sharpness, is asserted. The positions do not move.

There is now an open equation neighborhood of the compact interval
\([t_\alpha-1,t_\alpha]\). Its possible future margin may depend on
\(\alpha\); this is harmless for a backwards stopped process. The
range bound (CSO3.1) holds uniformly on all the required backward
intervals. WCR3 also supplies the favorable upper/lower range on any
small later neighborhood of an interior \(\widehat t<0\).

Apply ONE TVA/TRC construction to the clipped function, using a receiving
compact containing the UNION of both initial fibres, the fixed
equation region, and the full compact
\([t_\alpha-1,t_\alpha]\times\overline{B_{L_*}}
\times\overline{A_1}\) of tested receiving velocities. The last set is
not needed for SAC's inequality alone, but explicitly preserves
receiving comparisons along every stopped physical observation time.
Choose its uniform approximation error and excess
global bound at most \(\alpha^2\). Subtracting the midpoint before TVA
and then making one common affine normalization gives a smooth
classical function \(F_\alpha\) with

\[
 0\leq F_\alpha\leq1\quad\hbox{on the entire receiving strip},
 \qquad
 TF_\alpha=L_{K_\alpha}F_\alpha+H_\alpha,
 \qquad |H_\alpha|\leq C\alpha,                               \tag{CSO3.3}
\]

on a neighborhood of the chosen killed cylinder. Its initial means obey

\[
 \int\varrho(a)F_\alpha(t_\alpha,\widehat y,a)\,da\leq C\alpha,
 \qquad
 \int\varrho(a)[1-F_\alpha(t_\alpha,\widehat x,a)]\,da
                                                    \leq C\alpha.          \tag{CSO3.4}
\]

TVA is written with normalized factor \(2-\sigma\). To get precisely
the physical bounds (CSO1.1), apply it with the parameters
\(\lambda/(2-\sigma),\Lambda/(2-\sigma)\). Its resulting physical
kernel then lies between \(\lambda|j|^{-d-\sigma}\) and
\(\Lambda|j|^{-d-\sigma}\). Each such kernel is the constant lower
stable baseline plus a nonnegative adaptive remainder supported away
from zero. The latter has finite total rate for each approximation.

Translate the common physical time \(t_\alpha\) to zero and rename the
positions \(x_\alpha^-=\widehat y\), \(x_\alpha^+=\widehat x\).
The same \(F_\alpha\), source, and \(K_\alpha\) work for both starts.
The approximation tolerance is chosen after fixing \(\alpha,R\).
This joint diagonal choice is essential: two unrelated approximations
would not establish a statement about one common residual dynamics.

## CSO4. A fixed killed domain with nonvanishing survival and a fixed channel

Choose \(V_*\) so large that

\[
 V_*\geq 4(8C_*+1),\qquad
                  C_{d,\sigma}\Lambda V_*^{-\sigma}\leq1/4,                 \tag{CSO4.1}
\]

where the constant is enlarged to be the PH2 maximal-displacement
constant. Set \(L_*=4(C_*+V_*+1)\), and use horizon \(T=1\).
Then initial velocities from \(A_0\) are well inside \(B_{V_*/2}\),
and initial positions are in \(B_{L_*/4}\). Staying in \(B_{V_*}\)
in velocity for one unit of elapsed time keeps the position in
\(B_{L_*}\).

This deliberately large fixed domain also avoids a vacuous geometric
obstruction in the proposed criterion: its speed radius and time horizon
permit trajectories to bridge the admitted compact positional separation.

Let \(D_J=4(V_*+1)\), choose

\[
 J(j)=j_0{\bf1}_{\{1/2<|j|<D_J\}},\qquad
       0<j_0\leq{\lambda\over2D_J^{d+\sigma}},\qquad
       q_J=\int J>0.                                         \tag{CSO4.2}
\]

Then \(J\leq(\lambda/2)|j|^{-d-\sigma}\).
Subtracting this independent channel gives (CSO1.3), and leaves a
positive state-independent Levy baseline plus the same finite adaptive
remainder. It therefore constructs an actual residual process by the
same interlacing/finite-proposal argument used in SAC3 and SCI.
In particular no general martingale-problem assertion for the original
rough coefficient class is needed here.

The residual upper bound remains \(\Lambda\), and evenness cancels
finite-annulus drift. Thus PH2 and (CSO4.1) give, for both initial laws,

\[
                         \mathbb P(\eta>1)\geq3/4.             \tag{CSO4.3}
\]

Consequently

\[
               \nu_\alpha^\pm(\mathcal O)
                    \geq(3/4)e^{-q_J}=:m_*>0.                \tag{CSO4.4}
\]

This conclusion is uniform even though each adaptive finite-proposal
rate may grow with the approximation index.

Finally fix the ABSOLUTE receiving annulus

\[
                  A_1=\{a:2V_*+1<|a|<2V_*+2\}.
\]

For every pre-exit velocity \(|v|\leq V_*\) and \(a\in A_1\), the
increment \(a-v\) lies strictly in the annulus of (CSO4.2). Hence

\[
                              J(a-v)=j_0.                    \tag{CSO4.5}
\]

The two fixed annuli \(A_0,A_1\) have different roles: \(A_0\) is the
common initial velocity law, and \(A_1\) tests receiving values at the
first independent \(J\)-jump. No equality between them is required.

## CSO5. The common occupation mass is O(alpha)

Define the one common receiver function

\[
           m_\alpha(t,x)={1\over|A_1|}
                       \int_{A_1}F_\alpha(t,x,a)\,da\in[0,1].
\]

SAC3, stopped at the FIRST independent \(J\)-jump, the actual residual
exit, or time one, retains every nonnegative actual exit value. Its
discount factor is \(e^{-q_Js}\). Averaging its exact inequality over
the common initial law \(\varrho\), then using (CSO3.3)--(CSO3.4) and
(CSO4.5), yields

\[
                 \int m_\alpha\,d\nu_\alpha^-\leq C\alpha.     \tag{CSO5.1}
\]

Apply the identical construction to \(1-F_\alpha\), with the SAME kernel
and residual process but the high starting position. Its source is
\(-H_\alpha\). This gives

\[
                 \int(1-m_\alpha)\,d\nu_\alpha^+\leq C\alpha.   \tag{CSO5.2}
\]

For \(\mu_\alpha=\nu_\alpha^-\wedge\nu_\alpha^+\), the two bounds imply

\[
 \begin{split}
 \mu_\alpha(\mathcal O)
 &=\int m_\alpha\,d\mu_\alpha+\int(1-m_\alpha)\,d\mu_\alpha\\
 &\leq\int m_\alpha\,d\nu_\alpha^-
                     +\int(1-m_\alpha)\,d\nu_\alpha^+
 \leq C\alpha.
 \end{split}                                                   \tag{CSO5.3}
\]

Together with (CSO4.4), this proves (CSO1.6) along any
\(\alpha_n\downarrow0\).

The measures are on physical \((t,x)=(-s,X_s)\) in BOTH copies.
There is no comparison between independently shifted clocks, no
conditional law selected by endpoint values, and no process law
replaced by a reference stable law. The lower stable bound survives
after removing the testing channel.

## CSO6. Exact remaining obligation and what the reduction does not infer

A sufficient next theorem is (CSO1.7) for the finite-proposal residual
class just specified, one common initial density, and the fixed viable
domain and horizon. It is enough to prove it for residual kernels
arising from the joint TVA construction; proving it for every even
kernel with bounds \((\lambda/2,\Lambda)\), whenever its actual process
exists, would be stronger.

The positions remain allowed to vary in the compact separated set.
A subsequence makes them converge, but replacing them by their limit
positions would require a uniform continuity statement for the
occupation laws. That continuity is not available for free and is
not used in (CSO1.6).

Uniform overlap of every fixed coarse partition is insufficient. For
example, alternating fine checkerboard subsets of a fixed observation
box support two disjoint equal-mass densities; their masses on each
fixed coarse cell approach one another as the mesh shrinks, while
their exact common mass stays zero. This is a measure-theoretic
diagnostic, not a constructed kernel counterexample. It identifies
why fixed-bin occupancy or weak convergence alone cannot supply a
positive bound that was not already uniform at the fine scale.

Conversely, if actual measures have a UNIFORM positive common mass
and are tight, this property can survive a weak limit: select their
common positive submeasures and a convergent subsequence. The limiting
submeasure is dominated by both weak limits. Thus the obstacle is
obtaining a uniform positive overlap before the limit, not an alleged
general failure of overlap under weak convergence.

## CSO7. Near-local results and truncation do not yet provide that bound

The saved near-local theorem already proves the original target in its
own structural band below order two. It does not give a uniform
same-clock overlap estimate at an arbitrary fixed order outside that
band.

Replacing jumps smaller than a radius \(r\) by their Brownian covariance
would introduce an elliptic coefficient of order \(r^{2-\sigma}\),
which tends to zero at a fixed \(\sigma<2\), while the remaining finite
jump intensity is of order \(r^{-\sigma}\). The ADC mixed-diffusion
Holder bound deteriorates as a negative power of that elliptic
coefficient. No positive lower overlap constant uniform in \(r\) follows
from this approximation. Establishing convergence of killed actual
laws and a uniform overlap estimate would each need a separate proof.

Likewise, terminal spatial concentration remains possible even from a
full initial velocity density in the saved AVF focusing construction.
That rules out a universal terminal Lebesgue minorization as an automatic
shortcut. It neither refutes nor proves the measure-to-measure,
time-integrated overlap required here. The exact unresolved question
is whether one shared all-scale even kinetic dynamics forces positive
overlap of the two projected occupation laws in (CSO1.5).

