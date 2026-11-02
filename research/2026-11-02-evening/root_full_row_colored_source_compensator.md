# Full-row source compensation and its binary-color error

Date: 2 November 2026. Author: `/root`.
Status: complete auxiliary candidate; independent audit requested.
The authoritative Holder target remains unresolved. This note gives a
same-law interface between EPM/BQC and the source-clock programme, without
assuming a whole velocity graph or a phase density.

## FSC1. Actual-law and source hypotheses

Use ONE EPM-selected actual kinetic law on [0,T], in any dimension and
0<sigma<2, with the original even stable bounds. Retain its initial binary
label I and the exact continuous profile whenever the sharp-family
application is made. The forward filtration is usual and preserves those
martingales and EPM's actual-stopping-time future property.

Let N count a genuine finite category of physical velocity jumps, marked
with honestly revealed independent coins. Its predictable FORWARD intensity
is at most q. Restrict births to a deterministic interval compactly contained
in (0,T). A constant annular channel is an example; constant intensity is
not required. The standard exponential counting argument gives

    E exp(a N_T) <= exp(qT (exp(a)-1)),       a>=0.       (FSC1)

Future source marks are determined by the future phase jumps and fresh
independent marking coins. EPM's marked-future extension therefore gives
conditional independence of this future from the retained past, given the
current untagged phase. No extra initial label is included in that state.

Let G_t be the strict physical future phase/source-mark field, recovering
Z_t by right continuity. Its reverse usual completion is denoted H_r,
r=T-t. Let

    J_r=N_T-N_((T-r)-),
    P = the predictable reverse compensator of J.

J is a simple increasing cadlag class-D process, so Doob--Meyer applies.
P is increasing, predictable and cadlag, with P_0=0. It has no deterministic
time atoms, since J has none. At each predictable jump opportunity,

    m=Delta P=E[Delta J | H_(r-)] lies in [0,1].          (FSC2)

The count source is buffered, so there are no physical endpoint source
atoms. The compensator will nevertheless be allowed arbitrary random atoms.

## FSC2. An exponential moment including predictable atoms

For a>0 put b=1-exp(-a). The positive process

    Z_r=exp(b P_r-a J_r)                               (FSC3)

is a reverse supermartingale, initially one. Here is the atom check, which
cannot be omitted by using a continuous-intensity formula. At a predictable
P jump m, the conditional multiplier is

    exp(bm) E[exp(-a Delta J)|H_(r-)]
       =exp(bm)(1-bm) <=1.                             (FSC4)

For the continuous part of P, the first-order compensator contribution is
b dP+(exp(-a)-1)dP=0. Localizing P and J first makes the stochastic integrals
legitimate; positivity and Fatou remove the localization. These calculations
prove E Z_T<=1 even when P has infinitely many small predictable jumps.

Cauchy--Schwarz now gives

    E exp(b P_T/2)
       <=(E exp(bP_T-aJ_T))^(1/2)(E exp(aJ_T))^(1/2)
       <=exp(qT (exp(a)-1)/2).                         (FSC5)

In particular, with a=log 2 and b=1/2,

    E exp(P_T/4) <= exp(qT/2).                         (FSC6)

This is stronger than the earlier p^p count-moment bound. It concerns the
CANONICAL compensator, not arbitrary prelimit projected clock densities.
It imposes no continuity or lower bound on its jump sizes.

## FSC3. The compensator is the limit of ordinary physical age clocks

Define the actual shot noise and its ordinary state projection by

    T_h(t)=h^(-1) int_(0,t] exp(-(t-s)/h)dN_s,
    a_h(t,z)=E[T_h(t)|Z_t=z],
    C_h(t)=int_0^t a_h(s,Z_s)ds.

The same future-projection argument as RTP gives
E[T_h(t)|G_t]=a_h(t,Z_t) at ordinary deterministic times. UNC3's elementary
future-tail proof uses only this identity and int T_h dt<=N_T. Consequently

    E C_h(T)^p <=p^p E N_T^p,                 p>1,       (FSC7)

in the present full-row setting. No pressure clock or ordinary graph is used.

For completeness, the weak limit is unique. Fix an arbitrary square-integrable
random variable H and its reverse martingale M_r=E[H|H_r]. For the reversed
age clock Ctilde_h(r)=C_h(T)-C_h(T-r), conditional expectation, predictable
compensation and stochastic Fubini give

    E[H Ctilde_h(r)]
      = E int_0^T {int_0^min(u,r)
          h^(-1) exp(-(u-s)/h) M_s ds} dP_u.             (FSC8)

The inner average tends to M_(u-) 1_(u<=r), apart from a deterministic
endpoint atom of P, which has zero expectation. It is bounded by sup|M|.
Doob's inequality and (FSC6) justify dominated convergence. Predictability
of P then identifies the limiting pairing with E[H P_r]. Thus

    C_h(t) -> C_t:=P_T-P_((T-t)-) weakly in L2

at every deterministic t, and weakly in L2(dt dP). The latter follows by
step approximation and the uniform L2 bounds. The physical C is increasing
and cadlag. It is FORWARD adapted: at each deterministic t its value is a
weak limit of F_t-measurable variables; the adapted subspace is weakly closed,
and rational right approximation gives the usual adapted version. In
particular C_0=0 and C_T=P_T.

The characteristic measure is the genuine POSTsource measure:

    beta(dt,dz):=E[delta_(t,Z_t) dN_t]
                =E[delta_(t,Z_t) dC_t].                 (FSC9)

Here is the trace payment. For a bounded continuous phase test f use its
physical future average F_delta(t)=delta^(-1) int_t^(t+delta) f(s,Z_s)ds,
with a constant endpoint extension. Projection onto the marked future gives
E int F_delta dC_h=E int F_delta T_h dt. For fixed delta, integration by
parts and the weak L2 convergence pass the left side to C. The actual
exponential layers on the right shrink to their own births from the
physical right. Finally delta decreases to zero; cadlag Z and finite total
clock mass give (FSC9). Testing a discontinuous phase path directly in weak
clock convergence would not justify this step.

The source-clock identification in CRC5 therefore extends to this EPM
setting. CRC's pressure approximation, entrance atom and whole-graph sector
claims are NOT being extended by this note.

## FSC4. The two colored source measures need not be equal

Write B_t=E[I|Z_t] in the actual ordinary posterior convention, and put

    L=E B_0^2-E B_T^2.

The actual future fields, including their honest source marks, have the same
label posterior at ordinary times. Use BQC's reverse martingale version and
its terminal-germ convention. Define the two red source measures

    beta_N^1(E)=E int I 1_E(t,Z_t)dN_t,
    beta_C^1(E)=E int I 1_E(t,Z_t)dC_t.

Both are dominated by the SAME uncolored beta from (FSC9). Equality of the
uncolored measures alone does not imply equality of these colored measures:
I is a past label in physical time and a terminal variable in reverse time.

For a bounded Borel test phi(t,z), |phi|<=1, its physical postphase value is
reverse predictable. Set

    R_phi=int phi(T-r,Z_(T-r)) d(J-P)_r.                  (FSC10)

This is a true square-integrable reverse martingale terminal value. Since J
is simple, its predictable variance is

    E R_phi^2
      =E int phi^2 dP-E sum phi^2 (Delta P)^2
      <=E N_T.                                         (FSC11)

This formula includes both continuous intensity and predictable Bernoulli
opportunities. It is not the generally false replacement of its variance
by E P_T with equality at atomic opportunities.

The actual terminal posterior B_T belongs to the initial reverse field;
the full future at physical zero has posterior B_0. Consequently

    (beta_N^1-beta_C^1)(phi)
      =E[I R_phi]=E[(B_0-B_T)R_phi].                      (FSC12)

Conditional orthogonality gives E|B_0-B_T|^2=L. Taking the supremum over
phi and using (FSC11) proves the total-variation estimate

    ||beta_N^1-beta_C^1||_TV <=sqrt(L E N_T).             (FSC13)

Here the norm is sup over |phi|<=1. The other binary color has the opposite
signed difference. This is an actual same-source estimate, not a comparison
of two arbitrarily chosen transition laws.

## FSC5. A sharper rare-error bound when the initial phase determines I

Assume B_0=I, as for distinct initial anchor fibres. Then

    d:=E|I-B_T|=2 E[B_T(1-B_T)]=2L.

Pathwise |R_phi|<=N_T+C_T. By (FSC1), (FSC6) and Cauchy--Schwarz,

    E exp(|R_phi|/8) <= exp(c_0 qT),
    c_0=(exp(1/4)-1)/2+1/4.                            (FSC14)

Put chi=|I-B_T|<=1. The probability density chi/d has relative entropy at
most log(1/d). The elementary entropy variational inequality therefore gives

    E[chi |R_phi|] <=8d[log(1/d)+c_0 qT].               (FSC15)

It follows, uniformly over the same bounded phase tests, that

    ||beta_N^1-beta_C^1||_TV
       <=C L[log(e/L)+qT],        0<L<=1/4.             (FSC16)

The zero-loss case follows by (FSC13). If b_N and b_C are the two colored
density ratios with respect to beta, (FSC13)--(FSC16) equivalently bound
int |b_N-b_C|d beta. This compares the genuine source color with the color
carried by its canonical clock, including singular source sectors.

## FSC6. Scope, possible use and remaining obligations

The new estimates hold with all original small jumps retained, arbitrary
radial coefficient complexity, and the same actual source chronology. They
require EPM's common future property; a shared formal generator is not enough.
The source intensity bound is fixed in a finite testing channel, as in FMC.

A legal born-path continuation of C follows by one independent exponential
inverse level, exactly as in BQC6. If one must compare its kernel with that
of N, use ONE initial coin selecting which of the two inverse-level sampling
rules is used, then apply EPM with that coin retained in the past. Equality
of birth measures without this common-rule argument would not by itself
identify rule-dependent conditional kernels.

The result brings the small binary information loss into the source-clock
construction quantitatively. It does not prove a positive lower bound for
L, that C is continuous, that source entropy is uniformly integrable, or that
the frozen observation current is source-paid. The full-floor short-time
calibration in this folder specifically forbids dropping its transport and
observation faces. The remaining closing task is a structural kinetic
communication estimate for the normalized sharp two-anchor family.

Dependencies inspected: EPM, BEM/BQC; RTP's future projection; UNC3's
future-tail moment proof; CRC5's compensator identification, with the
whole-graph-specific portions explicitly excluded. The exponential count
and compensator estimates above are derived here including their atom terms.
