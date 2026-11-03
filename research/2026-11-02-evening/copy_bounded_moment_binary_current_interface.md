# All-order binary current mass and original-profile monotone pressure

Date: 2026-11-03. Author: /root/copy_current.
The lawful time-after-space diagonal was identified by /root.
Status: auxiliary theorem; independent audit requested.
This note supplies the SAME-alive-law binary mass interface for BMC,
and a no-velocity-stop version of GSP for its monotone pressure.
The general born/source-age tag and the signed receiving gain remain
separate obligations.

## BCI1. Fixed bounded readout and actual populations

There is one position and one velocity. Fix

    psi(v)=arctan(v),     B=pi/2,
    C(v,w)=(v-w)(psi(v)-psi(w))>=0.                  (BCI1)

Use either the original sharp laws of FSG/UCR or the SAME selected
first-source laws of GSL/GSC/GCR. All original velocity rows retain
their full stable tails, at any 0<sigma<2. In the selected case there
is one actual distinguished bounded annular event per path; the
remaining row is K-j_A before that event and K afterward.

Let nu_t be the fixed mixture of the two immutable-label laws after
their genuine INDIVIDUAL fidelity stops. It is an unnormalized alive
law, with its labels I in {0,1} retained as actual marks. Assume the
FSG/GCR clearance on this same population: every opposite-label pair
has |v-w|>=a_K whenever its simultaneous position difference is at
most delta_K. The lost mass is O(1/K); all true death faces are kept.

First convolve ONLY in position with a nonnegative smooth COMPACTLY
SUPPORTED density phi_e. Let rho_e,j_e,m_e,P_e denote respectively
the observed moments of 1,v,psi(v),v psi(v). They come from ONE joint
phase-and-label observation. Set

    N_e=[[P_e,-m_e],[-j_e,rho_e]],
    Cov_e=rho_e P_e-j_e m_e.

The local transport moment needed here is available at every sigma:
the bounded-test product F(X)psi(V), with F'=phi>=0, pays
int phi(X)|V|dt locally by

    |v|<=1+(4/pi)v psi(v).

For the selected law split off the one actual forced psi increment,
whose total expected variation is bounded by 2B, instead of bounding
its unbounded hazard. This is precisely BMC2's bounded-test argument.
Killing only decreases these positive local transport integrals.
No global first-velocity moment is assumed or inferred.

Fix kappa>=sup L_K psi over the original upper-row class, and define
the threshold using ONE physical time

    zeta(t,v)=psi(v)-kappa(t-s),
    chi_a(t,v)=1_(zeta(t,v)<a),
    h_(I,a,e)=(rho_(I,a,e),j_(I,a,e)).                (BCI2)

Here the two tagged moments use I chi_a. In particular a projected
row for one color is not substituted for another color's row; any
actual generator flux is kept jointly with its original label mark.

## BCI2. Exact two-component algebra, with no velocity factor left over

At one observed base let nu be its unnormalized velocity/tag measure,
and write v,w, I,J for two independent posterior samples. Put

    W=v-w,       Ibar=(I+J)/2,       DeltaI=I-J,
    chi=chi_a(t,v),       chi'=chi_a(t,w).

The symmetrized contribution to N h_(I,a) is EXACTLY

    (W/2)(psi(v)J chi'-psi(w)I chi,
                                      I chi-J chi').        (BCI3)

Its average-tag and difference-tag parts are

    C_av=(Ibar W/2)(psi(v)chi'-psi(w)chi, chi-chi'),
    C_dif=(DeltaI W/4)(-psi(v)chi'-psi(w)chi, chi+chi'). (BCI4)

For every compact threshold strip |a|<=L,

    int |C_av|da<=C_L Ibar C(v,w),
    int |C_dif|da<=C_L |I-J||v-w|.                   (BCI5)

To verify the first bound suppose v>w. Below both readouts the term
is zero. Between them it is (Ibar W/2)(psi(v),-1), and the full
straddling length is psi(v)-psi(w). Above both it equals
(Ibar W/2)(psi(v)-psi(w),0), over length at most 2L. Boundedness of
psi proves the estimate; interchange endpoints if v<w. The second
bound follows directly from |psi|<=B and the strip length 2L.

This is where BMC improves the ordinary quadratic-moment matrix:
there is NO extra factor 1+|v|+|w| in the difference-tag term.
The formulas hold for arbitrary tags in [0,1], but the payment below
uses the specific immutable BINARY tag and its actual clearance.

## BCI3. Both terms are paid at every stable order

For two actual paths let D=X-X', W=V-V', and
Z=psi(V)-psi(V'). For any nonnegative smooth probability density g
put F(y)=int_(-infinity)^y g. The product F(D)Z has nonnegative
streaming term g(D)C(V,V')dt.

The bounded test psi has globally bounded original-row drift and
quadratic-variation rates. Under a selected law split its actual
distinguished increment off as finite variation; a pair has at most
two such increments, each bounded by 2B. The two product endpoints,
the residual drift, and those finitely many increments therefore give

    E int_s^T g(D_t)C(V_t,V'_t)dt<=C,                (BCI6)

uniformly in g, h<=1, and alpha. One first localizes the pathwise
streaming integral, then uses its positivity and Fatou. A nonexistent
global expectation of |V| never enters this argument.

The same upper bound holds after any genuine pair survival restriction
by positivity. For g_e=phi_e*check(phi_e), choose e so that its support
lies inside the fixed clearance tube. UCR/GCR's SAME-TIME linear tube
bound gives

    E int_s^Theta g_e(D_t)|W_t|1_(I!=J)dt<=C_K.      (BCI7)

The spatial overlap identity, BCI3--7, and triangle inequality yield

    int_(|a|<=L) int dt dx |N_e h_(I,a,e)|<=C_(K,L), (BCI8)

uniformly in the small spatial observation width e, h<=1, and alpha.
Every term uses the same alive mixture and its same conditional
velocity/tag law. Unlike FCV4 this full-tail binary matrix-product
bound is valid also for sigma<=1.

The source intensity and original fidelity-selection constants remain
fixed in this assertion. Moving the annular channel to infinity and
letting its rate vanish does not preserve those constants.

## BCI4. Common time observation is paid by a diagonal, not a new count bound

UCR/GCR control paths paired at the SAME physical time. They give no
uniform bound for cross-time pairs generated by arbitrary joint time
and space smoothing. The following order is sufficient for BCI8.

Fix e>0 first. On each compact spatial region and bounded time strip,

    0<=rho_e<=M||phi_e||_infinity,
    |m_e|<=B rho_e,
    int (|j_e|+|P_e|) dt dx<infinity.                (BCI9)

Likewise the threshold-tagged density is uniformly bounded, whereas
its velocity moment is locally L1 after threshold integration.
Convolve the whole phase/tag/generator/source data in time by one
common kernel of width delta, and form BCI2 at the OBSERVED time.

For fixed e, the threshold-integrated moment functions converge in
L1 as delta decreases to zero. For the moving readout threshold, its
additional discrepancy is bounded by

    int da |chi_a(t,v)-chi_a(t',v)|<=kappa|t-t'|.

After multiplying by 1 or |v| and integrating the common observed
phase law, BCI9 pays this discrepancy. Equivalently, use Bochner L1
continuity of time convolution for the threshold functions and retain
the explicit observed-time correction above.

Every entry of N_e h_(I,a,e) is a product of one locally L1 first-
moment factor and one uniformly bounded density factor. The bounded
factors converge almost everywhere along a subsequence; the L1
convolutions are uniformly integrable. Thus these products converge
in L1 on compact base and threshold strips. This proves

    N_(e,delta) h_(I,a,e,delta)
                  ->N_e h_(I,a,e) in L1_loc as delta->0.       (BCI10)

Choose delta=delta(e) by diagonal exhaustion of compact strips so
that the error is at most e on each previously included compact.
The BCI8 bound survives on EVERY retained compact under this lawful
diagonal, and hence for the limiting measure by exhaustion. This does
not assert a global mass bound for every jointly smoothed approximant.
No uniform cross-time crossing estimate has been assumed. Endpoint extensions
and time localization carry their true physical faces, as in the
particular chart theorem being used.

## BCI5. Original continuous-profile fidelity on monotone pressure

There is also a useful strengthening of GSP, requiring its original
square budget but NO velocity exit. On the same actual laws assume

    sup_theta E|M_theta-I|^2<=C Delta,
    E[M^Q]_T<=C Delta,
    E int |M_- -I| |b|dt<=C Delta,                   (BCI11)

and the corresponding primed bounds. These are exactly GSC1--5 in
the selected experiment; the original-law version follows directly
from its martingale square budget. The original profile source is
subtracted in M and restored explicitly below.

Repeat GSP2--3 with the GLOBAL bounded Z=psi(V)-psi(V') rather than
a velocity-cutoff test equal to V. The transport term becomes
g(D)C(V,V') e^2, where e=M-I, and is still nonnegative. All bounded-
test constants are now global. The exact forced jump contribution
is still Delta J^* e_post^2, while Z_pre d[M^Q] retains the profile's
forced-jump square. BCI11 and GSC's actual postsource error pay every
term. Therefore

    E int_s^T g(D)C(V,V')[(M-I)^2+(M'-I')^2]dt
                                      <=C(Delta+Delta'),     (BCI12)

uniformly in g and h<=1, at EVERY 0<sigma<2. The residual cross bracket
costs C sqrt(h) Delta; residual drift costs C h Delta; endpoint,
profile-bracket, drift-cross and forced-postvalue terms cost C Delta.
No individual velocity moment or genuine velocity kill is required.
Nonnegative alive restrictions may again be retained by domination.

With synchronized Gaussian spatial observation define the positive
monotone pressure

    dPi_(psi,e)=(1/2)p_e^2 C(v,w)
                    nu_e(dv,di,dm)nu_e(dw,dj,dm')dt dx.       (BCI13)

The cross-law version replaces p_e^2 by p_i,e p_j,e and uses their
actual joint observations. BCI6 and BCI12 give uniform total mass
and recorded-error bounds for these measures.

For each fixed profile and h, identify the original continuous U in
every marked pressure limit LOCALLY first. Restrict observed (t,x,v,w)
to a compact set. Then C(v,w) is bounded. The portion with a latent
position separated from the observed compact by a fixed distance has
mass at most a polynomial in e^-1 times exp(-c/e^2); only the finite
path masses are needed for this estimate. On the remaining portion,
uniform continuity of U identifies its latent and observed values.
One may discard the nonnegative recorded-error contribution of the
far portion; its observed U-error is bounded on the tested compact.

Consequently every resulting marked Radon pressure limit Pi_psi obeys

    int [(U(t,x,v)-i)^2+(U(t,x,w)-j)^2]dPi_psi
       <=C[Delta+Delta'+(b-a)^2||f||_infinity^2].     (BCI14)

Here M=U-int_a^t f, and the two source-square costs are added separately
if they differ. Exhaust compact marked sets to obtain the global
bound by monotone convergence. This passage uses no global first
velocity moment, no uniform U continuity over a varying sharp family,
and no unproved trace of an arbitrary Borel posterior. It is the fixed
ORIGINAL continuous function U, with observation removed first for
each profile. Singular monotone-pressure components are included.

## BCI6. What this supplies to an own-chart construction

BCI8--10 pays the otherwise missing binary horizontal pair mass for
the bounded-moment chart of this SAME genuinely alive law. Its single
transport terms are locally finite by BCI9. The original-row bounded-
readout vertical hinge has finite mass at all sigma by BMC17--18.
Each label's true initial/death/terminal measure and its actual finite
annular source have finite threshold-integrated boundary mass because
psi and its readout hinge are bounded on compact threshold strips.
No post-death velocity first moment is needed for those faces.

If the nonconservative own-chart construction supplies its stated
finite mass/psi-source clock, common-observation inverse map and
actual physical pushback, these estimates are the binary-current mass
inputs for that construction. This note does not substitute a killed
moment matrix into an OLD unmodified chart. The finite measure death
sources must be included by that own-chart theorem, not discarded.

There is still no corresponding bound for a GENERAL born/source-age
tag B. The algebraic difference part is then |B-B'||v-w|, which can
be nonzero for equal immutable labels. FSG/GCR clearance and the
binary crossing estimates do not apply to those pairs. Nor do BCI8
or BCI14 supply a favorable signed receiving-log current. They pay
precise all-order binary mass and original-U monotone-pressure
interfaces; the source-sensitive comparison remains to be proved.

## BCI7. Exponential monotone-pressure clocks without any velocity moment

For the actual pair define

    A_t^g=int_s^t g(D_r)C(V_r,V'_r)dr,  ||g||_1=1.

The proof of BCI6 is CONDITIONAL at every actual stopping time S.
Its two bounded product endpoints have a universal conditional bound,
the residual drift rate is bounded, and at most two distinguished
bounded increments remain. Consequently

    E[A_T^g-A_S^g | F_S]<=C_psi                     (BCI15)

with no dependence on the incoming position or velocity, g, h<=1,
or alpha. No original-profile estimate is required for this assertion.
The source law is unchanged; its potentially infinite terminal hazard
is represented by the at-most-two actual remaining events.

The clock is continuous. Stop after successive completed increments
of size m>2C_psi. Conditional Markov inequality using BCI15 gives
probability at most one half of completing each additional increment.
It follows that for fixed c_psi,C_psi'>0,

    sup_g E exp(c_psi A_T^g)<=C_psi'.                (BCI16)

Thus monotone pressure has a stronger clock budget than the unbounded
quadratic-velocity pressure. Any genuine alive restriction only
decreases the clock. In the selected experiment, GSC4 applies to
A wedge K_* and samples each actual inverse-level stopping time, so

    E int |M_t-I|d(A_t^g wedge K_*)<=C K_* Delta_1,
    E(A_T^g-K_*)_+<=C exp(-c_psi K_*),              (BCI17)

where Delta_1 is the paid original absolute-error budget. Square-error
BCI12 is stronger when its separate input is available. These cap
statements do not identify the last limiting pressure-atom fraction
from an ordinary physical endpoint; ACS5's allocation warning remains.

## BCI8. Uniform velocity and position tails of the pressure marks

This section uses the genuine weak-sigma maximal tails supplied by
the original bounded-initial-phase construction and GCR7's selected
counterpart. Let theta be smooth, 0<=theta<=1, zero on [0,1/2],
and one on [1,infinity). For R>=1 put

    f_R(v)=R int_0^v theta(|z|/R)/(1+z^2) dz.         (BCI18)

It is odd, nondecreasing, bounded uniformly in R and flat on
[-R/2,R/2]. Its first and second derivative bounds are C/R and
C/R^2. Splitting the full original row at mark size R therefore gives

    |L_K f_R|<=C R^(-sigma),                        (BCI19)

also for the residual K-j_A row. If max(|v|,|w|)>=2R, then

    |psi(v)-psi(w)|<=C|f_R(v)-f_R(w)|.               (BCI20)

Indeed if both endpoints are on the same tail beyond R, the latter
difference is exactly R times the former. Otherwise the interval
between them includes [R,2R] or its reflection, over which the f_R
increment is bounded below by a fixed positive number, while the
psi increment is at most pi. These cases cover all endpoint orders.

Apply the bounded-test product F(D)[f_R(V)-f_R(V')] as in BCI6.
Its endpoints have expectation O(R^(-sigma)), because f_R is bounded
and supported where |V|>R/2. Its residual drift costs O(R^(-sigma)).
If the source marks have size at most W_A and R>=4W_A, a distinguished
increment satisfies

    |Delta f_R|<=C W_A R^(-1)1_(|V_pre|>=R/4).

The actual source prevalue is bounded by the path maximum, whose
weak-sigma tail is uniform under the selected law. Thus the at-most-two
forced increments cost O(R^(-1-sigma)). Positivity and BCI20 yield

    E int_s^T g(D)C(V,V')
               1_(max(|V|,|V'|)>=2R)dt<=C R^(-sigma). (BCI21)

This proves a UNIFORM weak-sigma tail for the two pressure velocity
marks, not merely their ordinary-time distributions. No first moment
has been introduced at sigma<=1.

There is a spatial counterpart. Under bounded initial positions,
the same maximal estimate and X'=V give

    P(sup_(s<=t<=T)max(|X_t|,|X'_t|)>Q)<=C Q^(-sigma).

The selected left law has this property by GSL9's fixed macroscopic
survival density and the original maximal bound. Stop at the first
such spatial exit. BCI15 pays every remaining pressure increment
conditionally by C_psi, and hence

    E int_s^T g(D)C(V,V')
                  1_(max(|X|,|X'|)>Q)dt<=C Q^(-sigma). (BCI22)

For more general initial laws retain their actual initial-position
tail in this bound. Position continuity keeps this first-exit argument
literal; no position overshoot or velocity moment is substituted.

The Gaussian overlap formula factors the observed common position
into its overlap density g_e(D) and a centered Gaussian about
(X+X')/2, of width comparable to e. Thus BCI22 implies an observed-
position tail C Q^(-sigma)+C exp(-cQ^2) uniformly for e<=1. With
BCI21, this gives actual uniform tightness of the full monotone-pressure
marks on the RETAINED closed time slab, including any limiting time-face
atoms. It does not identify those atoms with an unmarked physical face.
This tail payment strengthens BCI14's local-first passage and prevents
mass from being silently lost at spatial or velocity infinity.

The f_R construction and its source-event tail payment were suggested
by /root. The conditional-clock and spatial first-exit deductions are
the direct BCI6 product argument at actual stopping times.

## Provenance

The matrix is BMC's bounded monotone moment matrix; its two-component
binary splitting is derived in BCI3--5. FCV3--4 gives the corresponding
quadratic-moment formula, whose extra common-velocity factor restricted
its full-tail payment to sigma>1. UCR supplies the original-law linear
tube estimates, and GCR extends them to the same selected GSL law.

GSP `copy_good_slab_original_profile_pressure.md`,
2fe470c66aa876e53a6ba8284c713754bc7ab4d4, gives the complete selected-law
error product with true forced postvalues; BCI5 changes its velocity
test to the global bounded monotone psi and proves the resulting
no-velocity-stop pressure passage. GSC is
0d9f76549b6674b673ce454831ec78ad04db80bd; GCR is
72799dea76fafcb9f7b5ecb7fc4a7c8cc463beef. All three exact source notes
and the complete UCR/FCV statements were read for this derivation.
