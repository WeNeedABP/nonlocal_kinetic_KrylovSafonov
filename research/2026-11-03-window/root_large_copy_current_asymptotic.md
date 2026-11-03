# Large copy amplitude isolates an unavoidable positive information current

Date: 3 November 2026. Author: /root.
Status: complete auxiliary candidate; independent audit requested.

This gives the exact large-amplitude behavior of EWR's original spatial
current. It is useful when source-age transfer is improved by making the
independent copy fast. That improvement does not make the current small:
the signed physical-time part vanishes, while the nonnegative copy-heat
part has an explicit generally positive limit.

Exact source read completely: EWR,
`../2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
`eef042befe06f2fde5a5e206bba7b154bb39a08b`.
Its all-four-face definition and sharp-family lower-copy trace are retained.
The original upper-row maximal split is the one proved in PTC/CST.
No new claim about an original-threshold RHF chart is made.

## LCA1. Original law, copy and information

Let an actual conservative kinetic law on [0,T] have X'=V, the usual
pure-jump zero symmetric-truncation drift, and an increment-even stable
upper row of order 0<sigma<2. The lower bound and Markov property are
not needed for this calculation. Assume the initial phase is supported
in one fixed compact set. Retain a binary initial label I with

    m=E I,       0<=m<=1.

All constants below are uniform over such actual laws with the same
upper-row constant and initial compact set. For A>=1 let G_(A,h)^x
be the spatial coordinate of the independent additive kinetic copy
from EWR. Its density is a scalar dilation of an isotropic sigma-stable
density, with spatial width comparable to

    ell_(A,h)=(A h^(1+sigma))^(1/sigma).              (LCA1)

Fixed normalization constants are absorbed throughout. Define

    E_A(t,h)=E[( E[I | X_t+G_(A,h)^x] )^2],
    F_A(t,h)=E_A(t,h)-m^2,
    r_A(t,h)=m-E_A(t,h).

Thus 0<=F_A<=m(1-m) and r_A is the actual observed binary risk.
No conditional observation law is asserted to preserve the physical row.

## LCA2. Uniform flattening above the shrinking copy boundary layer

Choose once and for all

    sigma/(1+sigma)<p<min(1,sigma).                  (LCA2)

This interval is nonempty for every sigma in (0,2). The original stable
maximal estimate gives

    E sup_(t<=T)|V_t-V_0|^p <= C T^(p/sigma),
    sup_(t<=T) E|X_t|^p <= C_(T,initial compact).     (LCA3)

Indeed integrate min(1,C T R^(-sigma)) against p R^(p-1)dR, then use
X_t=X_0+tV_0+integral_0^t(V_s-V_0)ds. No full first or second moment
is inserted at low stable order.

For the unit stable spatial density g, its integrable first derivative
and scaling imply

    ||g(.-z)-g||_1 <= C min(1,|z|) <= C |z|^p.

Compare the joint law of (I,(X_t+G_(A,h)^x)/ell_(A,h)) to the product
of the ORIGINAL Bernoulli law of I and the unit copy density. Their
joint L1 distance is at most

    E ||g(.-X_t/ell_(A,h))-g||_1
       <= C min(1,ell_(A,h)^(-p)),                  (LCA4)

uniformly in t and in the actual law. Independence of the copy is the
only factorization used. The binary quadratic perspective q^2/p is
Lipschitz in the two nonnegative color densities, since its partial
derivatives stay bounded on 0<=q<=p. Therefore

    0<=F_A(t,h)
       <= C min(1,A^(-p/sigma) h^(-p(1+sigma)/sigma)). (LCA5)

The exponent p(1+sigma)/sigma exceeds one. Splitting the h integral
at a constant multiple of A^(-1/(1+sigma)) gives, for fixed H>0,

    sup_(t<=T) integral_0^H F_A(t,h)dh
          <= C_H A^(-1/(1+sigma)).                  (LCA6)

The boundary-layer exponent is independent of the auxiliary choice p.
At fixed H the sharper pointwise bound

    sup_t F_A(t,H) <= C_H A^(-p/sigma)              (LCA7)

also holds. All these estimates are uniform over the original full-row
family; they are not a calculation for a frozen surrogate law.

## LCA3. Separate physical time and copy heat by exact signed faces

Fix a>0, 0<h0<H and w(t,h)=exp(-a(t+h)). Define the signed physical-
time information functional by its exact distributional integration
by parts:

    P_A(h0,H)
      = e^(-aT) integral_(h0)^H e^(-ah) E_A(T,h)dh
         - integral_(h0)^H e^(-ah) E_A(0,h)dh
         + a integral_0^T integral_(h0)^H w E_A(t,h)dh dt.
                                                        (LCA8)

This is integral w partial_t E_A, interpreted through its complete
faces. Subtracting m^2 changes no term in total. Hence LCA6 proves

    |P_A(h0,H)|<=C A^(-1/(1+sigma)),                 (LCA9)

UNIFORMLY in the lower copy floor h0>0 and in the original law.

For each fixed t, increasing h amounts to applying additional spatial
stable convolution, because the spatial noise parameter is proportional
to A h^(1+sigma). Data processing gives partial_h E_A<=0. Thus the
copy-heat functional

    H_A(h0,H)=integral_0^T integral_(h0)^H
                           w(-partial_h E_A)dh dt >=0          (LCA10)

is well defined at every positive floor. Equivalently, retaining all
of its faces and its weight derivative,

    H_A(h0,H)
      =e^(-ah0) integral_0^T e^(-at)E_A(t,h0)dt
        -e^(-aH) integral_0^T e^(-at)E_A(t,H)dt
        -a integral_0^T integral_(h0)^H w E_A(t,h)dh dt.

Their sum is EXACTLY EWR's four-face functional:

    W_A(h0,H)=B_w(E_A)=P_A(h0,H)+H_A(h0,H).          (LCA11)

Where the physical covariance-flux representation is used, it retains
EWR/LVM's prescribed signed spatial cutoff convention. No absolute
integrability of the current at h=0, and no bound for a different RHF
chart current, is inferred from LCA8.

## LCA4. The exact fixed-law fine-copy and large-A limit

For every fixed t and A,

    lim_(h->0) E_A(t,h)
       = E[(E[I|X_t])^2] =: E_exact(t).              (LCA12)

This approximate-observation fact holds even for a singular spatial law.
For proof, data processing gives E_A<=E_exact. Approximate the bounded
posterior E[I|X_t] in L2 of the actual X_t law by bounded continuous
functions. Evaluating one such function at X_t+G_(A,h)^x converges in
probability, and then in L2 by boundedness, to its evaluation at X_t.
Optimality of the observed posterior supplies the reverse limiting
inequality. No density or decoder modulus is assumed.

Dominated convergence in the four bounded faces allows h0->0 in LCA11.
Next LCA6--7 show that all positive-copy face deviations from m^2
vanish as A->infinity. Consequently

    lim_(A->infinity) lim_(h0->0) W_A(h0,H)
       = integral_0^T e^(-at)
              Var(E[I|X_t])dt.                     (LCA13)

By LCA9, the same limit is carried entirely by H_A. For a perfectly
spatially readable label I=chi(t,X_t) at dt dP-almost every point,
the value is exactly

    m(1-m)(1-e^(-aT))/a.                            (LCA14)

It is positive for any nontrivial label, without needing a phase moment
or a pointwise spatial density. This is a conditional statement about
that label property, not a construction of an unrestricted whole-graph law.

## LCA5. Uniform sharp-family consequence with the correct limit order

Use EWR's actual sharp family, with common compact initial phase and
balanced initial labels m=1/2. At each FIXED A choose its lower horizon
h_alpha->0 as in the audited PST/EWR trace, so

    epsilon_(A,alpha)=integral_0^T r_A(t,h_alpha)dt ->0
                                      as alpha->0.             (LCA15)

The trace constant may depend on A. No uniform-in-A claim about that
constant is needed. Subtracting m^2 in all four faces, LCA6--7 give

    |W_A(h_alpha,H)-m(1-m)(1-e^(-aT))/a|
       <= C A^(-1/(1+sigma))
            +epsilon_(A,alpha)+C h_alpha.           (LCA16)

The constant C is uniform over the actual sharp family and A>=1.
Therefore the iterated liminf and limsup, first alpha->0 and then
A->infinity, both equal

    (1-e^(-aT))/(4a).                               (LCA17)

The physical-time part is uniformly O(A^(-1/(1+sigma))). The
nonnegative copy-heat part has precisely the same positive limit
as the total current. Thus making the copy arbitrarily fast cannot
by itself provide a vanishing upper bound for EWR's current.

## LCA6. What this means for source-age transfer and FCW

A genuine broad-source age/current transfer may become uniform down
to the fine-copy face when A is large; that is a useful independent
improvement. If it transfers the OWN spatial-copy current, it must
also transfer the positive copy-heat contribution in LCA10. That
contribution is quantitatively nonvanishing in the sharp-family order.

FCW controls original-profile intrinsic work for an original-threshold
RHF current in the OWN chart of a buffered selected GSL slab. It does
not identify that current with LCA11 for the linear-age population.
In particular, a vanishing FCW bound cannot be assigned to the copied
current without a separate identity paying LCA10 and every changed
law, source, gauge and face. This is an exact original-law obstruction
to that identification, stronger than a frozen-law analogy.

The unrestricted target remains unresolved. The new conclusion is a
uniform large-copy asymptotic and an explicit surviving term which a
complete current argument must handle.
