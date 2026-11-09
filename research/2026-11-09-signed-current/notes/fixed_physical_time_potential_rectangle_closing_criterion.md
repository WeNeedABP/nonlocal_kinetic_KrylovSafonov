# A fixed-physical-time potential can close an exponentially averaged ledger

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: FPRC (distinct from the folded Pucci row FPR).
Status: **conditional closing criterion; no coefficient potential is proved**.

The exponential rectangle integration is inherited from EWR. The point
here is a precise relaxation of the required derivative of a candidate
coefficient potential: after averaging in physical time, only its COPY
derivative at fixed physical time is needed. No derivative of that
potential, or of its coefficient label, in physical time is used.

## 1. Abstract hypotheses with the original current retained

Let `t` denote physical time and `tau` copy age. For each native
parameter `alpha`, suppose on `0<=t<=T`, `0<tau<=tau_*` that

    0<=R_alpha(t,tau)<=B,
    (partial_tau-partial_t)R_alpha
       <= J_alpha+h_0(tau)R_alpha+nu_alpha.          (FPRC1)

Here `J_alpha` is the complete signed current still left by the
chosen native ledger, including any source squares already reserved
in that ledger. The remainder `nu_alpha` is a finite signed measure
whose positive part has the stated native control. All inequalities
are distributions on positive-age rectangles. This is not a license
to replace `J_alpha` by a frozen-row current or to omit a receiving
refit.

Suppose a candidate `Q_alpha>=0`, locally integrable on those
rectangles, obeys

    J_alpha<=-partial_tau Q_alpha
                    +h_1(tau)R_alpha+xi_alpha,      (FPRC2)

where the derivative holds at FIXED physical `t`, and
`h=h_0+h_1` is nonnegative and integrable on `(0,tau_*)`.
The current and the potential in FPRC2 refer to the same actual
physical prior and the same full observation as in FPRC1.

No `partial_t Q_alpha` is assumed to exist. In particular a label
used to define `Q_alpha` may be merely measurable in physical time,
provided FPRC2 itself is proved in the stated distributional sense.

Assume the finite-age physical traces of `R_alpha` exist and satisfy
the same bound `B`. For every fixed `T`, assume that the averaged
positive errors and the fine face vanish along the native limit:

    int_[0,T]x(0,tau_*) e^(-ct)
                   d(nu_alpha+xi_alpha)_+ <= e_alpha(T),

    liminf_(delta->0) int_0^T e^(-ct)
        [R_alpha(t,delta)+Q_alpha(t,delta)]dt
                       <= f_alpha(T),              (FPRC3)

with `e_alpha(T)+f_alpha(T)->0` as `alpha->0`. One may use a selected
positive-age trace sequence in the second line. The common sufficient
condition `Q_alpha<=C_alpha R_alpha` is NOT required here; an actual
averaged fine-face bound is what matters. On each strict positive-age
rectangle, enough integrability to take the traces and distributional
derivatives remains part of the hypotheses.

## 2. Exact averaging and its four faces

Set

    Rbar_alpha(tau)=int_0^T e^(-ct)R_alpha(t,tau)dt,
    Qbar_alpha(tau)=int_0^T e^(-ct)Q_alpha(t,tau)dt,
    Sbar_alpha=Rbar_alpha+Qbar_alpha,
    c>0.

Adding FPRC1 and FPRC2 gives

    partial_tau(R_alpha+Q_alpha)
       <=partial_t R_alpha+h(tau)R_alpha
                                   +nu_alpha+xi_alpha.         (FPRC4)

The physical derivative applies ONLY to `R_alpha`. Integration by
parts in physical time yields the exact face expression

    int_0^T e^(-ct) partial_t R_alpha dt
       =e^(-cT)R_alpha(T,tau)-R_alpha(0,tau)
                                           +c Rbar_alpha(tau). (FPRC5)

Thus, in the one-dimensional age distribution,

    dSbar_alpha
       <=[h(tau)+c]Rbar_alpha d tau
          +[e^(-cT)R_alpha(T,tau)-R_alpha(0,tau)]d tau
          +d m_alpha,                              (FPRC6)

where the positive variation of `m_alpha` is at most `e_alpha(T)`.
Both physical faces are explicit. There is NO terminal or initial
physical face of `Q_alpha`, because no physical derivative of it
occurred. Its two COPY-age faces remain in `Sbar_alpha`.

Since `R_alpha,Q_alpha>=0`, FPRC6 gives

    dSbar_alpha <=[h(tau)+c]Sbar_alpha d tau
                    +B e^(-cT)d tau+d m_alpha.      (FPRC7)

The initial physical face was discarded only after using its favorable
negative sign. The terminal physical face remains as an error.

All steps can be made first on `delta<=tau<=tau_*` and with smooth
physical cutoff approximations. The finite-age trace assumption gives
FPRC5 at the limiting endpoints; Tonelli handles the positive error
measures. The signed terms are never separately required to be
absolutely integrable at zero age.

## 3. Quantitative closing inequality

Let

    A_*=int_0^(tau_*)[h(tau)+c]d tau <infinity.

Measure-valued Gronwall on each positive-age interval, then the
fine-face sequence in FPRC3, gives

    Sbar_alpha(tau_*)
       <=exp(A_*)[f_alpha(T)+e_alpha(T)
                                      +B tau_* e^(-cT)].        (FPRC8)

The claim holds at any valid coarse trace; if necessary choose a fixed
coarse age from a positive-measure block carrying the same lower bound.
No smallness of `Q_alpha` at the coarse face is required, since
`Rbar_alpha<=Sbar_alpha`.

Suppose the native initialization and common copy give a coarse floor

    Rbar_alpha(tau_*)>=r_*>0                         (FPRC9)

uniformly in `alpha`. If the clock `A_*` and this floor can be fixed
independently of the subsequently chosen physical horizon `T`, one
sufficient order of choices is:

1. Fix the copy age, weight constant, integrable clock and a coarse
   lower bound on an INITIAL physical substrip `[0,t_0]`.
2. Choose one finite `T>t_0` large enough that
   `B tau_* exp(A_*-cT)<r_*/2`.
3. Take the native limit at that fixed finite horizon.

Then FPRC8 contradicts FPRC9. A terminal error that is merely a small
fixed number is sufficient in this order, because the coarse floor is
also a fixed positive number. It is not necessary to claim that this
terminal error itself tends to zero with `alpha`.

This horizon-uniformity premise must be checked for a concrete ledger.
For example, a positive copy density and uniform moments on a fixed
initial substrip can give FPRC9 independently of larger `T`; the native
remainder constants are then allowed to depend on the chosen finite
`T` as long as they vanish when `alpha->0` there. In contrast, if the
clock bound or available floor deteriorates with `T`, FPRC8 alone does
not establish that any such finite `T` exists.

An alternative is a varying horizon `T=T_alpha`. In that case ALL
of the required fine trace, error, clock and coarse-floor estimates
must hold uniformly along that choice. A favorable algebraic expression
such as the native AHB budget on logarithmic horizons is not by itself
a proof of the other uniformities. No varying-horizon passage is used
in the fixed-horizon criterion above.

## 4. Relation to the frozen research

EWR,
`research/2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
blob `eef042befe06f2fde5a5e206bba7b154bb39a08b`, uses
`exp[-c(t+tau)]`, annihilated by `partial_t-partial_tau`, and retains
all four rectangle faces. Its initial copied-risk block and favorable
face choices explain why one finite physical horizon can suffice.
FPRC does not re-prove EWR's observed-velocity current or inherit its
specific fine trace without checking the observation used here.

The new algebraic point in FPRC4--6 is that adding a FIXED-t copy
derivative to the native directed ledger does not introduce a
`partial_t Q` term. This is weaker than asking a potential to cancel
the current along each fixed `t+tau` diagonal. It is useful only if
the same current really satisfies FPRC2.

For an application to VSW/CBL, the corresponding two-variable
distributional ledger and averaged remainder must be obtained from
their positive-age diagonal identities on a common finite strip.
The change of variables `L=t+tau` preserves Lebesgue measure; the
physical strip and its strict future buffer must be large enough for
the entire selected rectangle. Full receiving rows, coefficient
refits, actual source signs, and the native limiting order remain
unchanged.

Neither a static weighted-risk identity for a DIFFERENT generator nor
the statement that some coefficient-weighted posterior is optimal
establishes FPRC2. The exact unmatched refit from
`coefficient_risk_refit_and_time_switch_test.md` is still present if
one uses that particular candidate. The coefficient potential itself
remains the substantive unresolved obligation.
