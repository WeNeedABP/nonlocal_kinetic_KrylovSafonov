# A global net source dual and its actual common forecast law

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **GND32**, version 1.
Status: proved fixed-stage actual-law reduction and a strictly weaker
native signed-history gate. Smallness of that gate is NOT proved.

The four lower source constraints of FCF32 need not hold at every
forecast value. They need not even hold with a small positive-part
loss at every physical time. This note gives the exact weighted NET
constraints sufficient for its spatial-decoder contradiction, an
exact four-dimensional dual for them, and an actual conservative
common forecast law realizing this dual up to vanishing fixed-stage
regularization. Its new existence step is a finite-dimensional
Brouwer fixed point after the causal PFC renewal construction.

## 1. Sources and scope

Read completely: FCF32,
`native_forecast_source_feedback_and_communication.md`, exact blob
`84cefccbfd835d4aa7301ec3c83b4af1eb631d1d`, and PFC32 v1.1,
`alternative_actual_padded_posterior_feedback_law.md`,
`1564ce77441c9849912e893879daee284b4f9298`. FCF's full actual-law,
source and decoder audit is
`../audits/alternative_audit_forecast_source_feedback_and_communication.md`,
`60685c8901593f349f8cfa246e83d253ce6d35e4`.
The native fields and their own original sources are ZDH32,
`native_zero_birth_drift_preserving_exponential_history.md`,
`5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`, at exactly FCF5--7's
scope. No old-law height, bracket or occupation estimate is used on
the new law below.

Fix a classical stage, a native alpha, one horizon `0<H<T_*`, and
a positive-length observation interval `I=[t0,t1]` inside `(0,H]`.
Use the full nonnegative original fields and bounded smooth hinges
from FCF:

    0<=H_i<=1, H_0 H_1=0, H_0+H_1<=1,
    b_*H_i>=-s_j,     s_j=a_j/D_alpha,
    H_i(0,z_i)->1 first in j.                           (GND1)

The original stable row is k_* in `[lambda,Lambda]`. All actual rows
constructed here lie in `[ell,U]=[lambda/2,Lambda+lambda/2]` and
depend only on `t,Y=X+(T_*-t)V,w`. The original immutable label I_0
and an honest alive flag are recorded in the joint law but are not
arguments of its physical row. To avoid confusion, I_0 denotes the
label and I denotes the observation interval throughout this note.

The complete conservative law continues after a source exit with the
SAME common forecast row. Source weights then vanish. Each stopped
formula includes the actual overshooting exit value and the complete
velocity receivers. We eventually subtract the bounded-weight exit
loss before using the conservative NDF overlap; it is not erased.

Set

    w_I(s)=Leb(I intersect [s,H]),  0<=s<=H.             (GND2)

This deterministic function is nonnegative, bounded by `|I|`, and
has integral `int_I t dt`. It is the exact Fubini weight for
time-integrated fidelity on I.

## 2. The four net constraints actually needed

For a candidate joint marginal M_t define the following bounded
nonnegative source weights and associated hinge indices:

    (omega_1,iota_1)=(w_I(t) 1_alive 1_(I_0=0),0),
    (omega_2,iota_2)=(w_I(t) 1_alive 1_(I_0=1),1),
    (omega_3,iota_3)=(1_alive H_0,0),
    (omega_4,iota_4)=(1_alive H_1,1).                    (GND3)

For one ACTUAL common forecast row q and its own joint history put

    x_l(q,M)=-int_0^H E_M[omega_l (b_q H_(iota_l)+s_j)]dt,
    N(q,M)=sum_(l=1)^4 [x_l(q,M)]_+.                    (GND4)

These are net source integrals, with the positive part taken AFTER
integrating time, hidden velocities and the forecast. They are not
the integral of pointwise or conditional violations.

Here is the exact sufficient conclusion. Let beta_j be the sum of
the two initial own-label deficits, with the label probabilities
included. The stopped Dynkin identity and Fubini give

    int_I E sum_i 1_(I_0=i)
                   [1-H_i(t wedge tau_j,Z_(t wedge tau_j))]dt
       <= |I| beta_j+s_j int_I t dt+[x_1]_++[x_2]_+.
                                                               (GND5)

Indeed, at each t the deficit is its initial deficit minus the
integral up to t of the actual alive source. Interchanging the two
time integrals gives exactly w_I. The source correction is at most
`s_j int_I t dt`, since the two tagged alive probabilities sum to at
most one. No stopping-time lower source bound is needed for GND5;
only the actual stopped Dynkin identity and its one weighted net
inequality are used.

For `J=1-H_0^2-H_1^2>=0`, the exact full-mark jump identity yields

    E J(H wedge tau_j,Z_(H wedge tau_j))
        +E int_0^(H wedge tau_j) sum_i Gamma_q(H_i)dt
       <= E J(0)+2s_j H+2[x_3]_++2[x_4]_+,
    Gamma_q(H_i)=int q |H_i(t,x,v+w)-H_i(t,x,v)|^2nu(dw).
                                                               (GND6)

This follows by integrating
`b_q J=-2 sum_i H_i b_qH_i-sum_i Gamma_q(H_i)` and using
`H_0+H_1<=1`. The two source integrals in GND6 are again NET
integrals over the whole horizon. Their sum alone could instead be
imposed as a single third test; keeping four tests makes the precise
comparison with FCF transparent.

Thus if N tends to zero in the native order, beta_j tends to zero,
and `s_j->O(sqrt(alpha))` as in FCF, then BOTH the time-integrated
own fidelity on I and the full bracket over `[0,H]` tend to zero.
The individual sources may have large intermediate violations.

Unweighted terminal fidelity alone is insufficient for this claim:
it gives no bound on how long a bounded hinge was small before
returning to one. The weight in GND2 is precisely the temporal
information required by the decoder, rather than an omitted face.

## 3. One global four-vector dual

Fix a symmetric finite controlled annulus
`C={rho<|w|<R}`. Put q=ell on its complement, retaining that whole
physical generator. For a frozen whole history M, let rho_t be its
ENTIRE conservative forecast marginal and define

    A_l^M(t,y,w)=E_M[omega_l delta_w^2 H_(iota_l)|Y_t=y],
    B_l(M)=-2 int_0^H E_M[omega_l
           (T H_(iota_l)+L_(ell,C^c)H_(iota_l)+s_j)]dt.
                                                               (GND7)

Here the material derivative is evaluated at the original phase.
All observables are bounded on the fixed-stage live compact; omega
is zero outside it. The full exterior action is literal. Conditional
versions can be chosen jointly measurable using the time-forecast
moment measures on standard Borel spaces.

Abbreviate integration against `dt rho_t(dy) 1_C nu(dw)` by int_M.
Then

    x_l(q,M)=(1/2)[B_l(M)-int_M q A_l^M].             (GND8)

The exact frozen-history minimum net violation is

    D_net(M)=(1/2) inf_(ell<=q(t,y,w)<=U)
                       sum_l [B_l(M)-int_M q A_l^M]_+
      =(1/2) max_(xi in [0,1]^4)
          {xi.B(M)-m int_M xi.A^M-r int_M |xi.A^M|},
    m=(ell+U)/2, r=(U-ell)/2.                         (GND9)

The dual vector xi is ONE constant vector across the entire time
strip and all forecast values. The row remains an arbitrary even
measurable function of `(t,y,w)` on the annulus. The finite measure
`dt rho_t nu|C` and four L1 moment maps make its attainable set a
compact convex subset of R^4. The same elementary compact minimax
argument as FCF proves GND9. Evenness is harmless because A is even
and its support maximizer is therefore even.

This is not a dual for optimizing a nonlinear path-law functional
over all policies. M is frozen in GND9. Section 5 constructs an
actual self-consistent law at which precisely this frozen dual is
attained, without differentiating M with respect to the policy.

## 4. Original reserve and comparison with stronger gates

Write `R_i=b_*H_i+s_j>=0`. The exact original-source expansion is

    B_l(M)=int_0^H E_M[omega_l int_C k_* delta^2H_i nu]dt
           -2 int_0^H E_M[omega_l R_i]dt
           -int_0^H E_M[omega_l
                      int_(C^c)(ell-k_*)delta^2H_i nu]dt.
                                                               (GND10)

Every favorable original convex/source reserve is retained. This
formula is evaluated on the new actual history when M is the law
constructed below; it does not invoke a source-law estimate from a
different occupation. The complement term is controlled only in the
fixed-stage annular procedure already declared by FCF, unless an
additional uniform estimate is actually supplied.

There are successive elementary weakenings of the gate. For a
frozen history, imposing the four constraints conditionally at each
`(t,y)` is stronger than imposing them after averaging y at every t.
Imposing their positive-part costs at every t is stronger than GND9.
In notation that uses the same weights GND3,

    D_net(M) <= int_0^H D_global_at_time(M_t)dt
             <= int_0^H int D_conditional(t,y)rho_t(dy)dt.
                                                               (GND11)

Each inequality follows by inserting a more restricted optimizer
into the larger control class and by
`[int f]_+<=int [f]_+`. Relative to FCF's UNWEIGHTED first two
tests, the last bound acquires only the fixed factor
`max(1,|I|)`. These inequalities concern one and the same frozen
history; they do not compare two different feedback laws.

The distinctions can be strict because source deficits can cancel
between forecast values or between physical times. They do not prove
that such cancellation occurs on the native counterfamily. RTO32
and root's all-orientation frozen calibration still rule out a
generic static inference; they do not evaluate GND9 over an actual
native history with its original source and birth constraints.

## 5. Actual common forecast realization of the NET dual

Choose fixed-stage eps,eta>0 and `r0(w)=min(|w|^2,1)`. For a frozen
history M let Xi(M) be the unique maximizer on `[0,1]^4` of

    Phi_M(xi)=xi.B(M)-m int_M xi.A^M
       -r int_M sqrt((xi.A^M)^2+eps^2 r0^2)-eta |xi|^2.
                                                               (GND12)

It is unique by 2eta strong concavity. At its maximizer the smoothed
support row is

    q_M(t,y,w)=m+r (Xi(M).A^M)/
                 sqrt((Xi(M).A^M)^2+eps^2 r0^2), w in C,
    q_M=ell on C^c.                                    (GND13)

The dependence of Xi on the WHOLE history prevents using a causal
Picard iteration on GND13 directly. The following finite-dimensional
fixed point resolves exactly that issue.

### 5.1 First hold the vector fixed

For each deterministic `xi in [0,1]^4`, define q by the right side
of GND13 with Xi(M) replaced by xi. At each time this row depends
only on the current marginal M_t. The same weighted conditional-RN
estimate used in FCF17 gives

    int min(rho_M,rho_N) |E_M[f|Y]-E_N[f|Y]|
                              <=2||f||_infinity ||M-N||_TV.

The scalar map `z -> z/sqrt(z^2+eps^2 r0^2)` is Lipschitz on the
fixed annulus, whose r0 has a positive minimum. Its derivatives
with respect to xi are bounded there as well. Consequently the
accepted proposal MEASURE obeys a bound of the form

    ||Q_(xi,M)-Q_(xi',N)||_TV
                    <=C_(j,C,eps,H)(||M-N||_TV+|xi-xi'|).
                                                               (GND14)

No density lower bound for rho is used. The entire joint state
includes the immutable label and honest alive flag; a live state
lies in the fixed source box. The uniform boundedness of the live
observables supplies the constants. Null forecast fibers can be
assigned an arbitrary allowed row without affecting proposal measures.

Use the full constant-ell kinetic baseline and finite proposal rate
`(U-ell)nu(C)`. The positive PFC renewal/Picard argument gives an
actual unique self-consistent joint marginal flow `M^xi` and its
interlaced path law, for every xi. Work on short intervals and
concatenate if the fixed-stage Lipschitz constant is large. The
same estimate, or the coupling of the finite proposal recursions,
and Gronwall give

    sup_(t<=H)||M_t^xi-M_t^xi'||_TV <=C |xi-xi'|.       (GND15)

True exit updates are included in the same joint transition. Paths
that agree before a proposal agree in their exit flags, so the
honest stopping record introduces no extra continuity requirement.

### 5.2 Then solve the finite-dimensional fixed point

The map `M -> Xi(M)` is continuous in the integrated/supremum TV
metric on marginal histories. To check this, the derivative of
GND12 with respect to xi is a sum of bounded original moment terms
and the smoothed conditional terms
`A_l (xi.A)/sqrt((xi.A)^2+eps^2 r0^2)`.
The weighted conditional-RN inequality, the positive annular r0
minimum, and boundedness of the observables bound their changes by
`C int_0^H ||M_t-N_t||_TV dt`. Strong concavity then bounds the
change in the unique maximizer by the same quantity divided by
`2eta`. The changing forecast marginal is included in this estimate;
it is not silently fixed.

Therefore

    xi -> Xi(M^xi)

is a continuous map from the compact convex cube `[0,1]^4` to itself.
Brouwer's theorem gives a deterministic xi_* with
`xi_*=Xi(M^xi_*)`. Put M=M^xi_* and use its already constructed
actual row. This row is exactly GND13 for its OWN history. There is
no circular assertion that a frozen prior generates itself: the
fixed-vector causal law exists first, and the continuous finite
dimensional fixed point is then taken over those actual laws.

Once chosen, xi_* and the marginal flow are deterministic. The
physical row is one function of `(t,Y,w)` and is used for both tags
and for all paths after exits. Its conservative kinetic family
therefore retains the common forecast structure needed for FCF/NDF.

### 5.3 Paid approximation error

For this actual M, the convex support smoothing in GND12 is the
dual of the control cost

    J_eps(q)=-eps int_M r0 sqrt(r^2-(q-m)^2),
    -eps r H int_C r0 nu <=J_eps(q)<=0.

The cube penalty has oscillation at most `4eta`. The same saddle
comparison as FCF16, now on the whole time-forecast measure, gives

    N(q_M,M) <=D_net(M)+2eta
                         +(eps r H/2)int_C r0 nu.       (GND16)

The integral of r0 over ALL marks is finite for every `0<sigma<2`.
Thus eps_j and eta_j can tend to zero first in j without an
unpaid count `nu(C_j)`. Constants in the fixed-point continuity
argument may grow with the stage, annulus and regularizers; no
uniform bound on them is claimed or needed for fixed-stage existence.

## 6. Exact native closure from the smaller actual-history gate

Choose the annuli and regularizers at each fixed stage and choose
one of the actual fixed points in Section 5. All material sources,
receivers, cutoffs and conditional moments below are those of this
one conservative common forecast law. The remaining sufficient gate
is

    lim_(alpha down to0) limsup_j D_net(M_(alpha,j))=0.  (GND17)

This is weaker than an integral of pointwise conditional deficits,
and also weaker than an integral of their global-at-time positive
parts. No estimate proving GND17 is supplied here.

If GND17 holds, GND16 and the original native birth/source schedule
make GND5 and GND6 tend to zero. On I the live part of the stopped
fidelity is the original conservative current fidelity. The omitted
post-exit part costs at most the time integral of the true exit
probability, which tends to zero first in j by the original growing
box and uniform row moment bound.

Choose a fixed large source velocity ball `|v|<=R` and a fixed
receiving velocity ball B separated from it. The full row lower
bound gives a positive stable density bound for all these receiving
marks. For each original label,

    (1-H_i(t,x,u))^2
       <=2(1-H_i(t,x,v))^2+2|H_i(t,x,u)-H_i(t,x,v)|^2.

Integrate against that label's actual original source measure on
I, over u in B. Its right side tends to zero by GND5, `0<=H_i<=1`,
and the full bracket GND6. At every receiver
`(1-H_0)^2+(1-H_1)^2>=1`. Thus the common part of the two
time-retaining original-position measures, restricted to the source
velocity ball, tends to zero.

On the other hand every constructed conservative row is a genuine
common forecast row. FCF Sections 2--3 give a uniform positive common
original-position mass over I, after conditioning on any fixed
positive earlier entrance time if needed. Choose R large enough
after that lower bound so that the two velocity tails remove less
than half the common mass; all row bounds are unchanged. Subtract
the true exit loss before the classical limit. This contradicts
the preceding vanishing common mass, in exactly the native order.

The argument needs no full phase density in the native limits, no
conditional source bound on individual y fibers, and no unweighted
terminal-to-intermediate fidelity shortcut. It preserves the exact
source quantities needed for a common physical-time decoder.

## 7. Concrete next mathematical test

GND10 and GND9 isolate the task: bound the ORIGINAL, time-integrated
conditional curvature imbalance after subtracting its positive
original hinge reserves, against ONE constant nonnegative four-vector
xi. The first two components carry the explicit weight w_I, and the
last two measure the full reservoir source. A prospective proof may
therefore use cancellations across both y and physical time that
FCF18 discarded. It must do so on the actual Brouwer/PFC history;
old-law curvature budgets are still unavailable.

The frozen examples show why no generic pointwise calculation can
replace this history test. Conversely, they supply no native-history
counterexample to GND17. The unrestricted target remains open.
