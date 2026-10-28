# Finite total-rate perturbations of a stable kinetic law cannot segregate tags

Date: 2026-10-28. Author: `/root/reset_trace`. Status: complete auxiliary
lemma; fresh audit requested. This supplies only the limiting-law overlap
step in the proposed separated-band compactness route. It does not prove
that the MRP/LSP construction preserves that coefficient class.

## FDG1. Actual predictable law and precise finite-difference premise

Fix T>0 and 0<sigma<2. Write

    nu(dw)=|w|^(-d-sigma)dw,
    K_0(dw)=a0 nu(dw),     a0>0.

Let P carry a conservative actual kinetic semimartingale with

    X_t=X_0+int_0^t V_s ds,

and velocity characteristics, relative to the truncation
`chi(w)=w 1_(|w|<=1)`, consisting of zero drift, no continuous martingale,
and predictable jump compensator K_t(omega,dw)dt. Assume

    K_t(dw)=k_t(w)nu(dw),
    lambda0<=k_t(w)<=Lambda0,
    k_t(w)=k_t(-w),                                    (FDG1.1)

up to the usual product-null sets. The multiplier may be predictable
and depend on the full past and on an initial tag; it need not be a
common Markov coefficient. Assume also the deterministic finite bound

    int |k_t(w)-a0| nu(dw)<=C_D                        (FDG1.2)

almost everywhere in time and path. More generally a deterministic
integrable time bound suffices, with its integral replacing C_D T.

Let I be an F_0-measurable binary variable with both values of positive
probability. Its conditional initial phase laws may be arbitrary; they
need not coincide. Then the two P-tagged spatial occupation measures on
(0,T) times R^d cannot be mutually singular. In particular no Borel
chi(t,x) can satisfy `I=chi(t,X_t)` for dt times P-almost every point.

## FDG2. A strictly positive likelihood with the initial law unchanged

Let N(dt,dw) be the actual jump measure of V and put

    h_t(w)=a0/k_t(w).

The ratio h is predictable and bounded above and below by strictly
positive constants. Moreover

    int |h-1| K_t = int |a0-k_t| nu <= C_D.

On the compact range of h, |log h| is bounded by C|h-1|. Therefore

    E_P int_0^T int |log h| N(dt,dw) <= C C_D T.

The random jump sum is absolutely convergent almost surely, despite
the infinite underlying stable jump activity. Define

    L_t=exp{int_0^t int log h N(ds,dw)
                    -int_0^t int (h-1)K_s(dw)ds}.      (FDG2.1)

Both terms are finite, so 0<L_t<infinity almost surely. This is the
stochastic exponential with relative jump h-1 of the compensated jump
integral. It is initially a positive local martingale.

Here is an explicit martingale verification. For any fixed p>1, the
compact positive range of h gives

    0<=h^p-1-p(h-1)<=C_p |h-1|.

The jump formula for L^p, stopped while L remains bounded and with the
usual integrability localization, hence yields

    E_P[L_(t stopped)^p | F_0] <= exp(C_p C_D t).

This follows by conditional Gronwall; equivalently multiply throughout
by each indicator in F_0 before applying the same estimate. Removing
the stops gives uniform integrability and a true martingale, with

    E_P[L_t | F_0]=1,
    E_P[L_t^p | F_0]<=exp(C_p C_D t).                  (FDG2.2)

Define Q on F_T by dQ=L_T dP. Strict positivity proves equivalence
Q~P on this finite horizon. Formula (FDG2.2) preserves the entire
F_0 distribution, including I and (X_0,V_0), not merely tag probabilities.
The reverse density is 1/L_T; it also has conditional mean one given
F_0 under Q. No claim of a uniform likelihood bound as C_D grows is
needed for this qualitative equivalence.

## FDG3. The changed velocity is the free stable process

The jump change-of-measure formula gives compensator

    h_t(w)K_t(dw)dt = a0 nu(dw)dt

under Q. Its truncation drift correction is

    int chi(w)(a0-k_t(w))nu(dw)=0.

This integral is absolutely convergent by (FDG1.2), and vanishes by
increment evenness. The continuous martingale characteristic remains
zero. Thus V-V_0 has deterministic isotropic stable characteristics
under Q, relative to the full original filtration.

In particular its increments are independent of F_0 and of the past.
One may check this without a Markov-selection assertion: the bounded
exponential test exp(i xi dot V) and its deterministic characteristic
exponent yield, for s<t,

    E_Q[exp(i xi dot(V_t-V_s)) | F_s]
        =exp[-a(t-s)|xi|^sigma],                       (FDG3.1)

where a>0 is the symbol constant of a0 nu. The exponential martingale
is a true martingale on each bounded horizon because its modulus is
bounded by a deterministic constant. Iterating the conditional
characteristic identity gives independent increments and independence
from all of F_0, including I. This conclusion is stronger than merely
having a deterministic one-time compensator in an unspecified law.

The kinetic position consequently has, conditionally on F_0, the law

    X_t = X_0+tV_0+S_t,
    E_Q exp(i xi dot S_t)
        =exp[-a t^(sigma+1)|xi|^sigma/(sigma+1)],      (FDG3.2)

where S_t is independent of F_0. The time integral formula follows by
the deterministic stochastic integral of the stable increments.

## FDG4. Positive projected densities contradict exact segregation

For each t>0, S_t has a strictly positive isotropic stable density p_t
at every point of R^d. For example its Gaussian subordination formula
is an integral of strictly positive Gaussian densities over a positive
finite stable clock. For either tag i, let mu_i be its initial phase
probability, unchanged by FDG2. The conditional spatial density under Q is

    q_i(t,y)=int p_t(y-x-tv) mu_i(dx,dv)>0             (FDG4.1)

for every t>0 and y. Thus both Q-tagged spatial occupations are equivalent
to Lebesgue measure on (0,T) times R^d. No common initial law, initial
density, or velocity moment is needed for this conclusion.

Equivalence Q~P preserves the almost-sure statement that the time
integral of a nonnegative label-defect indicator is zero. Hence an exact
P spatial label would remain exact under Q. But (FDG4.1) makes that
impossible for two positive-probability tags: each tag occupies almost
every time/position point in the measure-class sense. Equivalently each
Q-tagged projected measure is absolutely continuous with respect to its
P counterpart, so mutual singularity of the latter would force mutual
singularity of the former, contradicting (FDG4.1).

This is a qualitative overlap theorem. It does not assert a uniform
lower bound for the overlap as the finite perturbation budget grows.

## FDG5. The removed finite channel and one active annulus

The precise LSP form relevant to the proposed compactness route is

    K_t(dw)=a0 nu(dw)-J(w)dw
                  +R_t(w)1_E(w)nu(dw),
    E={r<=|w|<Cr},    0<r<infinity, C<infinity,        (FDG5.1)

where J is an even nonnegative integrable density, R is bounded and
predictable/even, and the FULL K still obeys (FDG1.1). In the repository,
J is a fixed multiple of `(1+|w|)^(-d-sigma)`. Then

    int |K_t-K_0| <= ||J||_1+||R||_infinity nu(E)<infinity.

Thus FDG applies directly; there is no need to pretend the removed J
vanishes outside the annulus, nor to replace it by an infinite-rate
perturbation. Adding J and homogenizing E are paid together by the
single likelihood (FDG2.1). If no active finite annulus survives, only
the J payment remains. Finite unions of finite annuli work identically.

The outstanding upstream obligation is to prove that the actual limit
under consideration has (FDG5.1), or the more general finite-difference
premise (FDG1.2). A support statement for a raw coefficient sequence is
insufficient if the MRP/Pucci realization selects new coefficients
outside that class. This lemma pays no such preservation interface.
