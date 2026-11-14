# The same-posterior source loss has a uniform positive-age trace

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **FPT**, version 1.
Status: proved positive-age value comparison; independent audit requested.
The future test retains the ONE frozen IRA posterior. Its replacement by
a moving posterior or the native decoder remains an explicit obligation.

## FPT1. Exact source geometry

Use the actual original first-product population, exact natural
continuation, and IRA/RKR experiment. Fix

    t=T-tau,     0<tau<=1,     a=A_0 tau,     A_0>=1,
    z=log(tau_*/tau),         epsilon>=0,

and let u_0(f)=u(T,tau,f) be this experiment's own posterior.
The output weight is denoted by h_out to distinguish it from an age.
Let B_t^* be the SAME two-channel natural receiving source from TGS6,
including its original source time, immutable bit I, and bounded
original-to-natural source weight. No receiver is changed.

For i in {0,1} define

    phi_i(f)=h_out(f)|i-u_0(f)|^2,

    Phi_0(x,v,i)=E_Z phi_i(x+tau v+epsilon Z).             (FPT1)

TGS gives the exact source domination

    -D_k/tau <= C/(tau z) B_t^*(Phi_0).                 (FPT2)

For 0<b<=tau, continue a genuine receiver by the SAME full natural
law from t to t+b and use the frozen test

    Phi_b(x,v,i)=E_Z phi_i(x+(tau-b)v+epsilon Z).          (FPT3)

Then

    Phi_0(x,v,i)
       <=C P^Q_(t,t+b) Phi_b(x,v,i),    0<b<=tau,        (FPT4)

uniformly in the starting phase, tau, b, epsilon, and native
classical index. The constant can depend on the structural tuple,
the fixed terminal and output weights, and A_0.

In particular this is a genuine positive-age descendant value:

    B_t^*(Phi_0)<=C (B_t^* P^Q_(t,t+b))(Phi_b).           (FPT5)

The physical future coordinate is

    X_(t+b)+(T-t-b)V_(t+b)+epsilon Z.

Its free-flight center from the receiver is exactly x+tau v.
Neither the reference age nor a later posterior is inserted into
this coordinate. The parameter u_0 remains frozen throughout.

## FPT2. Uniform relative scores of the actual posterior loss

Write p_i(f) for the exact IRA output densities at (T,tau,epsilon).
Before the independent Gaussian floor, remove the common factor
h_out(f); their remaining kernels are positive mixtures of

    tau^(-d) g(v) K_a((f-x)/tau-v)k((f-x)/tau).

The exact K_a derivative bounds from RKP/PLP and the fixed relative
derivative bounds of k imply, with ell_tau=tau^(1+1/sigma),

    |D_f p_i|<=C ell_tau^(-1)p_i,
    |D_f^2 p_i|<=C ell_tau^(-2)p_i.                      (FPT6)

The common h_out factor obeys its own fixed relative bounds and
can be restored without changing these estimates. For epsilon>0,
apply positive Gaussian convolution BEFORE restoring h_out; all
relative inequalities persist. Thus no derivative cost depending
on epsilon is used.

When both colors have positive mass, positivity of the kernels
gives 0<u_0<1. Quotient differentiation in u_0=p_1/(p_0+p_1)
then yields

    |D_f u_0|<=C ell_tau^(-1)min(u_0,1-u_0),
    |D_f^2 u_0|<=C ell_tau^(-2)min(u_0,1-u_0).           (FPT7)

For example the relative bounds for u_0 follow by differentiating
p_1/p, and those for 1-u_0 by differentiating p_0/p. The product
rule therefore gives

    |D_f phi_i|<=C ell_tau^(-1)phi_i,
    |D_f^2 phi_i|<=C ell_tau^(-2)phi_i.                  (FPT8)

If one color has zero mass, the posterior is constant; the
identically zero loss case is immediate, and the other loss is
just h_out. It satisfies the same displayed bounds.

The source loss is therefore in a fixed relative-score class at
its ACTUAL observation scale. This fact is stronger than a fixed
Gaussian-floor derivative estimate and does not assume a modulus
for the native Bellman field or sharp spatial decoder.

## FPT3. Exact natural-law proof of the trace

Fix b in (0,tau], put rho_b=b^(1/sigma), and split the actual natural
generator at |w|=rho_b, exactly as in GOP. Its small drift is

    b^g_(rho_b)
        =int_(|w|<=rho_b)w q(w)[g(v+w)/g(v)-1]nu(dw).

The complementary finite receiving channel includes EVERY mark
|w|>rho_b. Its rate is at most C/b. Its annular first moment
recovers the removed part of the original canonical drift; it is
not also left in the small generator.

For 0<=r<=b let

    Psi_r(x,v,i)=E_Z phi_i(x+(tau-r)v+epsilon Z).          (FPT9)

Then (partial_r+v.grad_x)Psi_r=0. Its normalized small-jump
relative derivatives are structural: a physical mark w changes
the output by (tau-r)w, and

    (tau-r)rho_b/ell_tau
        <=tau rho_b/(tau tau^(1/sigma))
        =(b/tau)^(1/sigma)<=1.                         (FPT10)

The even principal part therefore has a paired second-difference
bound after w=rho_b y. The natural multiplier error is
O(rho_b|y|) and multiplies a first difference. Both are integrable
over |y|<=1 since sigma<2. Including the canonical drift inside
this paired formula gives

    |(partial_r+v.grad_x+L_small^g)Psi_r|
                                            <=C b^(-1)Psi_r.
                                                               (FPT11)

This is the same relative-generator calculation as GOP10/PLP8,
now for the frozen posterior loss. Positive averaging over Z
preserves the estimates.

Conditional Dynkin and Gronwall for the unkilled small law give

    E_small^Q Psi_b(Z_(t+b),i)>=exp(-C)Psi_0(z,i).

The no-large-event sublaw is that small continuation multiplied
by exp(-int kappa_(rho_b)), a path factor in [exp(-C),1].
Consequently its terminal expectation still bounds Psi_0 from
below by a structural positive multiple.

Finally the complete actual law contains this positive no-event
cohort and all its genuine large-event cohorts. Keeping the
former for a LOWER bound, without replacing the full law, proves
FPT4. This is a positive finite-channel interlacing argument.
There is no assertion that the actual law has no large jumps,
and no random last-event time is conditioned on as a stopping
time. Bounded tests and the relative generator bound justify
the localized limiting passage.

Since FPT4 is pointwise in the initial history and bit, it
integrates against the exact TGS source, including its bounded
latent source weights. This proves FPT5.

## FPT4. A uniform recent-age version

Choose fixed 0<c_1<c_2<1 and average FPT5 over b in
[c_1 tau,c_2 tau]. Combining with TGS gives

    -D_k/tau
       <=C/(tau z) * 1/[(c_2-c_1)tau]
            int_(c_1 tau)^(c_2 tau)
                 (B_t^*P^Q_(t,t+b))(Phi_b)db.           (FPT12)

This is a normalized genuine recent-source family. The total
coefficient is displayed; no inverse-age factor has disappeared.
The physical source is still B_t^*, the future time is t+b, and
the artificial terminal time T is unchanged. Its remaining
focal horizon tau-b stays positive on this chosen age range.

No original reference kernel or physical tail is cut off in
the preceding IRA/RKR current. The comparison only supplies
a positive descendant representation for its TGS upper bound.

## FPT5. Exact residual: a frozen-classifier Brier excess

Fix t,tau,b and let nu_b be the finite experiment obtained by:

1. starting at the actual source B_t^*;
2. continuing by the full natural law for age b;
3. observing F_b=X_(t+b)+(tau-b)V_(t+b)+epsilon Z;
4. applying the same output weight h_out(F_b).

Write p_b(f)df for its output law and v_b(f)=E_(nu_b)[I|F_b=f]
for ITS posterior. The trace's right side is exactly

    Loss_(nu_b)(u_0)
      =Risk(nu_b)+int p_b(f)|u_0(f)-v_b(f)|^2df.         (FPT13)

This identity is just conditional orthogonality of I-v_b.
It retains one fixed classifier u_0 from the original IRA
experiment on the left. It does not silently fit a second
posterior in FPT12.

Even a future native decoder bound for nu_b would only pay
Risk(nu_b), not the nonnegative calibration excess in FPT13.
Bayes optimality gives Risk(nu_b)<=Loss_(nu_b)(u_0), which
is the wrong direction for discarding that excess.

Also v_b is not automatically u(T,tau-b): nu_b has the
TGS source family and a focal physical observation, whereas
the future IRA experiment has its own parent population,
reference-age mixture, and terminal weights. Identifying
these posteriors would require a new common-measure ledger.

The next signed task is to derive and estimate the coupled
time/classifier evolution of the calibration term in FPT13,
with all actual source and receiver faces and the full RKR
negative forms retained. No such bound is proved here.

## FPT6. Exact inputs and provenance

- TGS v1, 68af9ef1ce1eaaeb3cc2671706463ecf7b1463e5:
  fixed genuine sources and same-posterior source domination.
- IRA v1, 7efbe8391d8029c7603886bca2c22c2c7f0bf4b5:
  exact observation, posterior, weights, and native order.
- RKR v1, the retained complete physical forms and open signed
  terminal-reaction obligation.
- GOP v1, d2ac04479c87eab3bee2e7810f39a3f1053903a0:
  exact rho-scale natural channel and canonical drift.
- PLP v1, e1fd82f6d88049969eaee1acc275396d9693b65e:
  ballistic pullback and relative small-law estimates.
- KLP-C v1, a7a566c80d48cfb935fe9569a5088f5bc1c23a1c:
  motivated the likelihood-class application. The one-sided
  trace itself only needs the positive no-large-event sublaw.

The relative-score trace was derived by this author and
discussed with /root before writing. It is a new value
comparison, not a claim that the old native field trace
or terminal-reaction gate has been closed.
