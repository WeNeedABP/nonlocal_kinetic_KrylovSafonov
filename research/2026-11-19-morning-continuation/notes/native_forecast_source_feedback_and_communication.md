# Common forecast feedback: actual law, exact source dual, and communication

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **FCF32**, version 1. Status: actual fixed-stage feedback
construction, exact constrained defect, and a conditional native closure.
The required smallness of the defect on its own history is NOT proved.

## 1. Exact sources and distinction from separate Markovization

Read completely: NDF,
`../../2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
`0f184cb691962419934f90accfa723bed27e1a36`, its independent audit
`6c5efb72f3213cace9b093f862d74cadf1b161c6`, and root reconstruction
`ef27d915b8f85a4ab7ed970af3ace66ca7beb472`; ZDH32 and its audit,
`5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78` and
`f0bdedf6d0fd5249df991880470d19b92fd414cc`; ODP32 v1.1,
`9edd85a43b8cd33bbb186cfeefc1c6de509875ac`; PFC32 v1.1,
`1564ce77441c9849912e893879daee284b4f9298`; and the bounded-hinge
reservoir source BSH28,
`../../2026-11-17-evening-continuation/notes/root_bounded_shifted_hinges_exact_reservoir.md`.
The conditional-moment and finite-proposal mechanisms extend PFC/ODP;
the bracket reservoir is BSH's mechanism with ZDH's zero births.

Fix a physical focus T_*>0, and work on 0<=t<=H<T_*. A COMMON
forecast row means one deterministic even function

    q(t,y,w), ell<=q<=U,
    Y_t=X_t+(T_*-t)V_t,
    physical row at (x,v) =q(t,x+(T_*-t)v,w).          (FCF1)

It is the same function for both original labels and for every hidden
velocity at a given y. Replacing the two labeled laws by two different
conditional projected rows does not meet this premise.

## 2. Full kinetic conjugacy, away from the focus

Put tau=T_*-t, and make the deterministic invertible change

    A_t=X_t/tau,     Y_t=X_t+tau V_t,
    r(t)=1/tau-1/T_*.

Since X'=V, the exact identities are

    dA_t=Y_t tau^(-2)dt,      dY_t=tau dV_t,
    dA/dr=Y.                                          (FCF2)

If eta=tau w is the new velocity increment, then
nu(dw)=tau^sigma nu(deta) and dt=tau^2 dr. Thus the transformed FULL
kinetic generator, acting on smooth phi(A,y), is

    y.grad_A phi +(1/2)int qtilde(r,y,eta)
                                   delta_eta^2 phi(A,y)nu(deta),
    qtilde(r,y,eta)=tau^(sigma+2)q(t,y,eta/tau).       (FCF3)

There is no hidden drift correction: the transformation is linear in
the jump variable, the original annular truncations are symmetric, and
the original row is even. This includes sigma<=1 and all outer marks.
The important property is that qtilde is independent of A.

On 0<=t<=H<T_* its ellipticity constants can be taken as

    ell_* =ell (T_*-H)^(sigma+2),
    U_*   =U T_*^(sigma+2).                           (FCF4)

An actual conservative consistent Markov family for FCF1 transforms
to precisely NDF1's class: cadlag velocities, no continuous martingale
part, zero symmetric-truncation drift, and one common velocity
transition family with the full bounds FCF4. A finite-interlacing
realization is sufficient. Neither uniqueness of arbitrary rough
martingale solutions nor a Lebesgue density in Y is required.

NDF consequently gives, for each physical 0<s<t<=H, a smooth density
of ORIGINAL X_t (or of its displacement conditionally on the full
state at s). For every fixed derivative order its uniform bound is
the NDF bound with elapsed r(t)-r(s), ell_*, U_*, followed by the
scalar spatial dilation X_t=tau_t A_t. All constants are structural
when T_*, H and a positive lower elapsed physical time are fixed.
This is ordinary-time original-position regularity, not merely a
terminal statement about Y_(T_*)=X_(T_*).

## 3. Uniform positive original-position overlap

For two initial phase points in one fixed compact set, with positive
label weights p_0,p_1, there is a positive lower bound for the common
part of their original-position laws, uniformly over the FCF1 rows
and over t in any compact positive-time interval [t0,H].

Here is a derivation using only the audited NDF inputs. Its velocity
tube lemma gives a uniform positive probability of placing A_t in
ANY fixed open spatial ball, because a bounded Lipschitz velocity
center path can be chosen with the required integral. The construction
is uniform over compact initial states and elapsed times bounded
above and below. Fourier inversion gives uniform bounded first
derivatives of both position densities. If a sequence of pairs had
common mass tending to zero, diagonal Arzela--Ascoli would produce
two locally uniform nonnegative continuous density limits. The tube
bound makes each limit assign positive mass to every open ball.
Their positivity sets are therefore open and dense, so their
intersection contains a ball on which both are positive. Their
common mass on that ball is positive, a contradiction to local
uniform convergence and the assumed vanishing common mass.

The same statement holds after the deterministic X dilation, and
hence after time integration over [t0,H]. Upper-row maximal moments
allow restriction of both original velocities to |V_t|<=R: first fix
the positive overlap lower bound, then take one sufficiently large
structural R so that the two removed velocity tails have smaller
total mass. No Lebesgue lower bound for a nonkinetic stable-like
adjoint law has been used. Spatial density here comes from the
position-independent KINETIC theorem NDF, after FCF2--3.

## 4. Four bounded native source tests

Use the globally nonnegative ZDH fields F_i,j, their exact ordinary
anchors, and the original pointwise row k_* in [lambda,Lambda]. They
satisfy

    b_* F_i,j <= a_j=A alpha+h_j+C M_j R_j^(-sigma),
    F_0,j+F_1,j>=s_alpha>0,
    F_i,j(0,z_i)<=2delta_j.                           (FCF5)

Choose a native threshold d_alpha, for example sqrt(alpha), with
2d_alpha<s_alpha. Let psi be a fixed smooth convex nondecreasing
minorant of the positive part, zero on (-infinity,0], with derivative
between zero and one, and linear of slope one after a fixed small
positive transition. Rescale that transition to d_alpha/4, and put

    D_alpha=psi(d_alpha) >=c d_alpha,
    H_i=psi(d_alpha-F_i,j)/D_alpha,
    s_j=a_j/D_alpha.                                 (FCF6)

Here psi denotes the rescaled function in the second line. These
are smooth fixed-stage functions, not nonsmooth unintegrable cusp
generators. They obey globally

    0<=H_i<=1, H_0 H_1=0, H_0+H_1<=1,
    b_* H_i>=-s_j.                                  (FCF7)

The last inequality is the exact convex jump formula applied to
d_alpha-F_i,j; every receiving value and nonnegative convex remainder
is kept. At the own anchor H_i tends to one first in j, and the other
hinge is zero. Thus the initial reservoir
J=1-H_0^2-H_1^2 has expectation tending to zero.

For the ACTUAL joint law include the original immutable label I and
the honest alive flag, but do not let its physical row read either.
At a fixed time define four source weights and associated hinges:

    (omega_1,iota_1)=(1_alive 1_(I=0),0),
    (omega_2,iota_2)=(1_alive 1_(I=1),1),
    (omega_3,iota_3)=(1_alive H_0,0),
    (omega_4,iota_4)=(1_alive H_1,1).                 (FCF8)

Let rho_t be the marginal of Y_t of the ENTIRE conservative joint
law. Conditional expectations below are with respect to that same
law given Y_t=y. The alive weights vanish after the true source exit.

## 5. Exact finite-dimensional source-feasibility dual

Fix a symmetric finite annulus C={rho<|w|<R}. The row will equal
ell on its complement, so its full small and outer marks remain.
Define, for l=1,...,4,

    A_l(y,w)=E[omega_l delta_w^2 H_(iota_l)(t,Z_t)|Y_t=y],
    b_l(y)=-2 E[omega_l {T H_(iota_l)
                       +L_(ell,C^c)H_(iota_l)+s_j}|Y_t=y].
                                                               (FCF9)

The material derivative is evaluated at the ORIGINAL phase. The
exterior generator contains its complete physical receivers. All
these conditional observables are bounded at a fixed classical stage
on the live compact, and A_l is even in w.

A common row q(y,w) meets the four REQUIRED lower source bounds

    E[omega_l b_q H_(iota_l)|Y=y]>=-s_j E[omega_l|Y=y]  (FCF10)

exactly when its curvature vector satisfies

    int_C q(y,w) A_l(y,w)nu(dw)>=b_l(y), l=1,...,4.

This asks only for the allowed actual lower source bounds. It does
not unnecessarily preserve each original action as an equality.
Put m=(ell+U)/2, r=(U-ell)/2, and A=(A_1,...,A_4). The exact
minimum TOTAL conditional source violation is

    D(A,b)=(1/2) inf_(ell<=q<=U)
                         sum_l [b_l-int_C q A_l nu]_+
      =(1/2) max_(lambda in [0,1]^4)
          {lambda.b-m lambda.int_C A nu
                              -r int_C |lambda.A(w)|nu(dw)}.   (FCF11)

To prove this, use x_+=max_(0<=lambda<=1)lambda x. The attainable
curvature vectors form a compact convex set in R^4: they are the
image of the weak-star compact interval of L-infinity controls under
four L1 linear functionals. Elementary convex minimax therefore
exchanges the compact vector minimum and the cube maximum. The
pointwise support function of [ell,U] is m s+r|s|, proving FCF11.
In particular exact feasibility means D=0. Equivalently,

    lambda.b <=m lambda.int_C A+r int_C|lambda.A|
                                      for every lambda>=0.     (FCF12)

Original k_*(t,x,v,w) does not itself supply a feasible common q:
it can vary over hidden velocities at one y. Its exact positive
source reserve is nevertheless retained in b_l. Indeed, writing
R_i=b_*H_i+s_j>=0, FCF9 can also be expanded as

    b_l=E[omega_l int_C k_*delta^2 H_i nu|Y]
         -2E[omega_l R_i|Y]
         -E[omega_l int_(C^c)(ell-k_*)delta^2 H_i nu|Y].
                                                               (FCF13)

Thus dropping the original convex reserve would impose a stronger
and potentially false feasibility requirement. The exterior term is
literal; it may be made small at a fixed stage by enlarging C, but
no uniform native core estimate is silently assigned to it.

## 6. A self-consistent actual forecast law attaining the dual up to cost

This frozen-law dual has a concrete actual-law realization with a
controlled regularization error. Fix eps,eta>0 and
r0(w)=min(|w|^2,1). For the conditional statistics of a candidate
joint law, maximize over lambda in [0,1]^4

    lambda.b-m lambda.int_C A nu
       -r int_C sqrt((lambda.A)^2+eps^2 r0^2)nu
       -eta |lambda|^2.                              (FCF14)

The maximizer lambda_M(y) is unique by strict concavity. Set

    q_M(t,y,w)=m+r (lambda_M.A(w)) /
                     sqrt((lambda_M.A(w))^2+eps^2 r0(w)^2), w in C,
    q_M=ell, w outside C.                            (FCF15)

It is even, state-only through y, and stays in [ell,U]. The actual
achieved source violations obey

    (1/2)sum_l [b_l-int_C q_M A_l nu]_+
       <=D(A,b)+2eta+(eps r/2)int_C r0 nu.            (FCF16)

For a direct proof, the smoothed support function in FCF14 is the
dual of the convex control cost
J_eps(q)=-eps int_C r0 sqrt(r^2-(q-m)^2)nu,
which lies between -eps r int_C r0 and zero. The cube penalty
changes sum of positive parts by at most 4eta. Saddle minimax gives
FCF15 as a minimizing primal control; comparing its objective with
an unregularized minimizer proves FCF16. The mark error is controlled
by the finite FULL integral int r0 nu, rather than by nu(C).

Here are the continuity details needed to make this an ACTUAL feedback.
At fixed stage, C,eps,eta all conditional A_l are uniformly bounded
functions of w, and b_l are uniformly bounded. The gradients of
FCF14 change by at most
C_j,eps,C (|b-b'|+sum_l int_C|A_l-A_l'|nu)
under a change of the conditional statistics. Its 2eta strong
concavity gives the same Lipschitz bound, divided by 2eta, for the
maximizer. FCF15 then gives a Lipschitz bound for int_C|q_M-q_N|nu
in this L1 norm of conditional statistics. The positive minimum of
r0 on the FIXED annulus is retained in these constants.

For any two finite joint laws M,N and bounded observable f, with
forecast marginals rho_M,rho_N, the elementary weighted conditional
Radon--Nikodym inequality gives

    int min(rho_M,rho_N)
          |E_M[f|Y]-E_N[f|Y]| <=2||f||_infinity ||M-N||_TV,
                                                               (FCF17)

up to the fixed convention for TV. It follows by writing the two
moment measures as conditional mean times their marginal, and bounding
both their difference and the difference of the two marginals.
Apply FCF17 to FCF9, then integrate over w. Thus the accepted finite
proposal measure, not just a pointwise conditional row, is globally
TV-Lipschitz in the candidate joint law. No division by a positive
Lebesgue density of Y is assumed, and no output padding is necessary
for this finite-statistic regularization.

Use the genuine full constant-ell kinetic baseline, with the immutable
label and honest exit flag recorded. Add proposal rate Lambda nu(C)
and accept with probability (q_M-ell)/Lambda, taking U-ell=Lambda
as in ZDH. Rejected proposals are identity transitions. The positive
renewal/Picard construction of PFC applies to this TV-Lipschitz
proposal-measure map and gives a unique self-consistent marginal flow
and its actual interlaced path law on the fixed strip. The coefficient
q(t,y,w) of the resulting law is deterministic once that flow is fixed.
It reads neither the particular I nor the particular alive flag.

Crucially, the SAME forecast row continues after a source exit; only
the source weights in FCF8 vanish there. Therefore its conservative
physical law retains the common Markov structure required by FCF2--4
and NDF. This construction does not paste a flag-dependent post-exit
row into a claimed common forecast family.

## 7. Exact conditional closure if the own-history defect tends to zero

Compute D_(alpha,j)(t,y) from FCF11 on the just constructed actual law,
and put

    Delta_(alpha,j)=int_0^H int D_(alpha,j)(t,y)rho_t(dy)dt.

Take eps_j,eta_j to zero first in j. Suppose, for one deterministic
choice of finite annuli and those regularizers, the genuine OWN-history
bound is

    lim_(alpha down to0) limsup_j Delta_(alpha,j)=0.   (FCF18)

Then this native counterfamily is impossible. Here is the complete
source/communication argument. Write e_reg for the time-integrated
regularization error in FCF16, and beta_j=O(delta_j/d_alpha) for the
small own-anchor hinge deficit. The first two actual lower source
constraints yield, at every t<=H, the own-tag fidelity bound

    E sum_i 1_(I=i)[1-H_i(t wedge tau_j,Z_(t wedge tau_j))]
                       <=beta_j+s_j H+Delta_(alpha,j)+e_reg.   (FCF19)

For the last two constraints use the exact full-mark identity

    b_q(1-H_0^2-H_1^2)
       =-2 sum_i H_i b_q H_i-sum_i Gamma_q(H_i),
    Gamma_q(H_i)=int q|H_i'-H_i|^2nu.

Since the reservoir is nonnegative and H_0+H_1<=1,

    E J(stopped endpoint)
      +E int_0^(H wedge tau_j)sum_i Gamma_q(H_i)dt
           <=E J(0)+2s_j H+2Delta_(alpha,j)+2e_reg.   (FCF20)

All literal exits and all physical marks remain in FCF19--20. Their
passage follows boundedness of H_i and the fixed-stage formula; no
curvature cost of a different law has been imported. For d_alpha=
sqrt(alpha), s_j tends to O(sqrt(alpha)) first in j. Thus FCF18 makes
both fidelity and bracket costs tend to zero in the native order.

To obtain the spatial decoder consequence, fix |v|<=R and a receiving
velocity ball B a positive distance from that source ball. The full
stable lower bound gives a positive common density lower bound on
all corresponding finite receiving marks. For each label i use

    (1-H_i(t,x,u))^2
       <=2(1-H_i(t,x,v))^2+2|H_i(t,x,u)-H_i(t,x,v)|^2.

Integrate against its actual source measure, over u in B and ordinary
time. FCF19--20 bound the right side by o(1). At every true receiver,

    (1-H_0)^2+(1-H_1)^2>=1,

because H_0 H_1=0. Consequently the common part of the two actual
time-retaining original-position measures, restricted to |v|<=R,
has mass o(1). The true growing-box exit probability tends to zero
first in j, so passage from the stopped ledger to the conservative
NDF law costs only o_j(1). This contradicts the structural positive
common mass established in Section 3. This proof never needs a
terminal receiving trace at the focus.

## 8. Where the unresolved defect lives

The common constant row q=ell has the correct allowed source sign at
H_i=0 and H_i=1. At zero its material derivative vanishes and its
full arrivals are nonnegative. At one all paired differences are
nonpositive, so L_ell H_i>=L_(k_*)H_i. Therefore

    R_bad,i=[-s_j-b_ell H_i]_+
            =1_(0<H_i<1)[-s_j-b_ell H_i]_+,
    D(A,b)<=sum_l E[omega_l R_bad,iota_l|Y].          (FCF21)

The exact curvature version, retaining the original favorable reserve,
is

    R_bad,i = [ (1/2)int(k_*-ell)delta_w^2 H_i nu
                              -(b_*H_i+s_j) ]_+.    (FCF22)

Thus intermediate heights and their complete paired curvature, not
merely the rarity of those heights, are the live issue. A finite
exterior-mark estimate uses (delta_w^2 H_i)_+<=2(1-H_i), but its
coefficient grows like rho^(-sigma) when the inner cutoff rho shrinks.
The classical small-core estimate C_j rho^(2-sigma) has no presently
proved uniform native constant. ZDH's finite-channel receiving height
bound cannot simply be declared a bound on that infinite small core,
and its old-law occupation cannot be transferred to the new feedback.

More precisely, ignoring only the explicitly retained exterior term
in FCF13 for this algebra, put a_lambda=sum_l lambda_l omega_l
delta^2 H_i and P_lambda=E[(a_lambda)_+|Y],
N_lambda=E[(a_lambda)_-|Y]. Original ellipticity and the wider
[ell,U] interval give the pointwise mark bound

    E[k_* a_lambda|Y]
      -{m E[a_lambda|Y]+r|E[a_lambda|Y]|}
       <=(Lambda-lambda)min(P_lambda,N_lambda)
                                  -(lambda/2)|P_lambda-N_lambda|.
                                                               (FCF23)

This identifies the exact conditional sign-cancellation defect over
hidden velocities. The original source reserve in FCF13 is then
subtracted as well. It explains why k_* is a witness before projecting
but need not be a feasible common row after projection. If the relevant
conditional signs agree, the wider row margin pays this part; a general
native estimate of the remaining cancellation is still absent.

The next concrete action is therefore to estimate FCF18 on THIS
regularized forecast-feedback law, using the full positive original
hinge reserve and its true receivers before discarding signs. Exact
feasibility is sufficient but not necessary: any bound making the
integrated allowed-source defect tend to zero closes Section 7.
The note supplies an actual law and a precise scalar gate, not a claim
that the gate is already satisfied.
