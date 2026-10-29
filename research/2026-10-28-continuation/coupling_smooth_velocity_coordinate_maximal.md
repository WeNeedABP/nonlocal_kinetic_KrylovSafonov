# Smooth velocity coordinates preserve the local stable maximal bound

Date: 2026-10-28. Author: /root.
Status: complete auxiliary candidate; independent audit requested.

## DMT1. Setting and exact transformed characteristics

Let V be an existing pure-jump semimartingale in R^d. Its predictable
jump density K_t(w) is even in w and lies between the usual stable
bounds of order sigma in (0,2). In symmetric truncation it also has
a deterministic smooth drift c(t,V_t). Consider a time-dependent
global velocity diffeomorphism Phi_t, C1 in time and C2 in velocity,
whose derivative singular
values are between l>0 and L<infinity and whose second derivative
has norm at most M. On the pre-killing region assume exactly

    partial_t Phi_t(v)+D Phi_t(v)c(t,v)=0.

The time derivative need not be small. Let Z_t=Phi_t(V_t). Its jump
increment at pre-jump v is

    Delta_t(v,w)=Phi_t(v+w)-Phi_t(v).

Change of variables in w gives a transformed stable-comparable jump
density. It need not be even. The constants depend only on the
original stable bounds,d,sigma,l,L. For the truncation
z 1_(|z|<=r), its predictable drift is exactly

    b_r(t)=PV integral Delta_t(V_(t-),w)
                         1_(|Delta_t(V_(t-),w)|<=r)K_t(w)dw.   (DMT1.1)

Indeed the ordinary time/drift terms cancel by hypothesis. In the
change-of-variable semimartingale formula the subtracted original
linear compensation integrates to zero over every symmetric annulus.
Formula(DMT1.1) is the symmetric-cutoff limit of their difference;
the estimate below proves its convergence. No drift is discarded.

## DMT2. A uniform truncated-drift estimate

For r small enough that M r<=c(l,L),

    |b_r(t)|<=C Lambda M r^(2-sigma).                         (DMT2.1)

Here is a direct proof, valid even when K is merely measurable in
the increment. Fix the pre-jump base and put A=D Phi_t(v),

    Delta_+=Aw+R_+, Delta_-=-Aw+R_-, |R_±|<=M|w|^2/2.

Pair w and -w using the ORIGINAL evenness. Where both transformed
increments have magnitude at most r, their sum is bounded by M|w|^2,
and |w|<=r/l. The corresponding integral is at most C M r^(2-sigma).
Where neither increment is retained the contribution vanishes.

Where exactly one is retained, |w|<=r/l and

    ||Aw|-r|<=C M r^2.

For the stated smallness of r this is an ellipsoidal annulus on which
|w| is comparable to r. Its volume is at most C M r^(d+1): use the
linear change of variables Aw and the radial shell thickness C M r^2.
The retained increment has magnitude at most r, and the kernel is
at most C Lambda r^(-d-sigma). This part is also bounded by
C Lambda M r^(2-sigma). These estimates are uniform in the lower
symmetric cutoff and prove(DMT2.1) and the existence of(DMT1.1).
When M=0 the transformed truncation is symmetric and b_r=0 exactly.

## DMT3. Maximal estimate at the natural scale

Stop before leaving the region where the preceding hypotheses hold.
For an elapsed time h and sufficiently small r, decomposition at a
fixed small multiple of r gives

    P(sup_(u<=h)|Z_(t+u)-Z_t|>r | F_t)
                                     <= C h r^(-sigma),       (DMT3.1)

with the bound truncated by1. The jumps larger than that cutoff have
rate at most C r^(-sigma). The compensated smaller-jump martingale
has predictable quadratic variation at most C h r^(2-sigma), so its
maximal probability is at most C h r^(-sigma). Its predictable drift
has total magnitude at most C h M r^(2-sigma); for h<=kappa r^sigma
and M r sufficiently small this is less than r/4. For larger h the
right side can be made at least one by its constant. This proves the
claim. All estimates are conditional and also apply after stopping.

Multiplication of the characteristics by a predictable clock rate
bounded above and below preserves the same conclusions, after a
fixed change of constants. The cancellation condition is imposed in
the time coordinate in which Phi and c are written.

## DMT4. Fourier consequence and exact required interfaces

Suppose additionally that the transformed velocity family is literally
strong Markov in its deterministic time parameter, and consider a
fixed bounded velocity domain. Let an additive observable F(t,z) have
uniformly bounded first two z derivatives, a uniformly nondegenerate
transpose derivative in every frequency direction, and uniformly
continuous time dependence of its first z derivative. For a varying
family require one common modulus of this continuity. Bounded first
time derivatives uniformly across the family are sufficient.

The NDF/VCF finite-receiver proof applies at all sufficiently small
scales to this family. Its ingredients are the stable upper bound,
the pointwise stable lower bound for an original finite reset channel,
the conditional maximal estimate, and a common Markov continuation
after the reset. Increment evenness is used in those sources to
obtain the maximal estimate; DMT2--3 replace precisely that use.
The two controlled loops are placed about one common velocity center;
time variation of D_zF produces only a smaller phase error on blocks
h=kappa r^sigma. Boundary-shell exit alternatives and common killed
minorants use the same maximal estimate and original receiver floor.
The resulting killed Fourier-TV bound at high frequency is

    ||Q_xi(s,t)||_(infinity->infinity)
                 <=C exp[-c(t-s)|xi|^(sigma/(1+sigma))].       (DMT4.1)

Low frequencies are included by increasing C. Constants may depend on
the fixed diffeomorphism/observable/domain bounds, but not on rough
base or increment dependence of the original kernel. This consequence
imports the detailed NDF/VCF construction rather than a new unproved
weak uniqueness statement.

Strong Markov structure must be supplied by an actual raw construction,
an invertible velocity change, or an already legitimate monotone-clock
time change. A closed projected generator alone is insufficient. For
the quadratic-phase application the raw autonomous state(Y,W,Vperp)
is strong Markov by finite interlacing, so its monotone Y-clock and
invertible E-coordinate provide exactly that interface.

The lemma does not assert that an arbitrary non-even stable kernel has
the required cancellation. It proves it for the displayed smooth
coordinate transforms of an ORIGINAL even kernel with its actual
drift retained. It does not prove unrestricted kinetic regularity.
