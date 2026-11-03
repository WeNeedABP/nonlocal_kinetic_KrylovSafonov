# Averaging the pure-cohort bridges: fidelity improves, terminal faces remain

Date: 2026-11-03. Author: /root/copy_current.
Status: exact auxiliary identities; independent audit requested.
This refines the POINTWISE transfer gate in CBT. It does not remove the
macroscopic signed current or the original-source receiving obligation.

## ACB1. Same original process, a family of restarted bridges

Fix the original marked P law on [a,b], its genuine constant-rate source
lambda_A, and h>0 with ell h<b-a. For each deterministic
s in I_h=[a,b-ell h], use PCT with its source age RESTARTED at s and
terminal t_s=s+ell h. Its probability law Q_(h,s) has density

    (c/M) sum_(s<tau<=t_s, source) exp[(tau-s)/h],
    c=1/h,       M=lambda_A(e^ell-1).

These are all tilts of the SAME original path law. The source set,
actual continuations, and any original label are unchanged. Each
individual bridge has conservative base mass and momentum; the
continuation after its distinguished birth is the original one.

## ACB2. The time-averaged fidelity has no inverse-h loss

Let R_t be a bounded nonnegative P-submartingale, 0<=R_t<=1.
For a source time tau define the deterministic edge weight

    w_h(tau)=c int_(I_h intersect[tau-ell h,tau])
                                  exp[(tau-s)/h] ds.

Then 0<=w_h<=e^ell-1, with equality whenever the entire displayed
start interval is retained. Tonelli and optional conditioning give

    int_(I_h) E_Q(h,s) R_(t_s) ds
       <=(1/M) E_P sum_(tau in[a,b], source) w_h(tau) R_b
       <=(1/lambda_A) E_P[(N_b-N_a)R_b].                (ACB1)

For the first inequality, at fixed s the source-weight sum is
F_(t_s)-measurable and R_(t_s)<=E[R_b|F_(t_s)]. One conditions before
integrating s. Thus no future error is falsely compensated as
predictable. The truncated weight w_h retains both outer time edges.

If E_P R_b<=epsilon, the fixed-horizon Poisson count yields

    E_P[(N_b-N_a)R_b]
       <=C epsilon log(e/epsilon)/log log(e^e/epsilon). (ACB2)

For completeness, split at an integer k. The low-count part is at
most k epsilon, while
E[N;N>k]=m P(Poisson(m)>=k), m=lambda_A(b-a).
The Chernoff bound (em/k)^k and
k=O_m(log(1/epsilon)/log log(1/epsilon)) make the latter O_m(epsilon^2).
This proves ACB2, with harmless adjustment away from small epsilon.

The Poisson Orlicz estimate and its first-source improvement are already
used in the repository's source-clock arguments. The new point here is
the exact sliding-slab identity ACB1 for the PCT family. It explains
why CBT's sharp epsilon/h estimate at ONE prescribed slab cannot be
extrapolated to its start-time average. For an actually capped source
restriction with at most k events, the same optional calculation pays
k E R_b; that restricted cohort is not silently called the full PCT
bridge or assigned its conservative moment equations.

For an unbounded PDE error, ACB1 requires the corresponding integrable
submartingale and source product to be paid separately. A clipped error
is bounded but need not remain a submartingale. Neither distinction is
removed by this averaging identity.

## ACB3. The averaged population has an exact nonzero terminal-face source

Now work at interior times t for which every start s in[t-ell h,t]
is admitted. Denote the unnormalized PCT population at time t by

    nu_t^(s)=D_(s,t) mu_t+kappa_(s,t) N_t^(s),
    kappa_(s,t)=exp[(t-s)/h],
    D_(s,t)=lambda_A(e^ell-kappa_(s,t)).

Integrate the population of all currently living slabs:

    bar_nu_t=int_(t-ell h)^t nu_t^(s) ds.                (ACB3)

Its explicit positive phase weight is

    bar_nu_t=[d_h+E_P[A_h(t)|Z_t]] mu_t,
    d_h=lambda_A h[ell e^ell-(e^ell-1)]>=0,
    A_h(t)=sum_(t-ell h<tau<=t, source)
                          [exp(ell-(t-tau)/h)-1].       (ACB4)

Indeed integrating c exp[(tau-s)/h] over t-ell h<=s<tau gives the
displayed kernel. The total mass is M ell h, consistently with ACB3.

Define the ACTUAL compact-window exponential tag and phase measure

    H_h^cut(t)=c sum_(t-ell h<tau<=t, source)
                                      exp[-(t-tau)/h],
    N_h^cut(t)=E[H_h^cut(t)|Z_t] mu_t.

Then the full averaged phase equation is exactly

    (partial_t+v partial_x)bar_nu
       =L_K^* bar_nu+(e^ell-1)beta_A,post
                                  -e^ell N_h^cut dt.  (ACB5)

There are two equivalent checks. Differentiate the kernel in ACB4:
its value at age zero is e^ell-1, its derivative is
-c exp(ell-age/h), and its value at the age cutoff ell h is zero.
Alternatively integrate PCT4 and KEEP the moving slab edges:
new slabs enter with M mu_t, while exiting slabs contribute the
genuine terminal face -e^ell N_h^cut. The integrated PCT interior
source is (e^ell-1)(beta_A,post-lambda_A mu dt).
The incoming edge M mu exactly cancels that negative old-law term,
leaving ACB5. This second derivation identifies the terminal face
without treating it as an artificial decay.

Both terms on the right of ACB5 are nonnegative measures before
their indicated subtraction. Their GLOBAL masses agree, but their
local base mass and momentum projections need not. Therefore the
averaged population does NOT inherit conservative local moment
equations merely because each individual bridge has them. Its raw
hinge is not declared convex. Dividing ACB5 by ell h normalizes the
population and restores an explicit source/death scale of order 1/h.

At outer physical-time edges one uses the truncated range of starts,
and retains its actual entrance/exit terms just as w_h in ACB1 does.

## ACB4. Exact consequence for the current route

Start-time averaging can improve an original source-fidelity transfer
and can be useful inside a genuinely integrated current identity.
It does not permit averaging the conservative raw-chart conclusions
while suppressing the pure-recent terminal measure. That measure is
the explicit unpaid face in ACB5. Nor does ACB1 give overlap of two
opposite-color ballistic priors or a Borel fixed-volume hitting bound.

Any successful use must either keep the individual h-slab charts and
pay their actual endpoints, or estimate the terminal cohort in ACB5
in the chart and current in which it occurs. The new scalar probability
law representation does not by itself supply that estimate.

Dependencies: PCT's exact tilted law and faces, CBT's pointwise
likelihood comparison, the original source count and optional
submartingale inequality. The source-count Orlicz step is inherited
from the existing MCT/FCT clock analysis; no new all-purpose entropy
contraction is claimed.
