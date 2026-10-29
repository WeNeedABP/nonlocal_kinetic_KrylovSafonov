# Finite additive spatial frequency rank gives bounded transition densities

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new proper-class theorem candidate; author reconstructed,
independent audit requested. No unrestricted target claim.

Inputs read in full:

* BCS, `trace_bounded_copy_spectrum_uniform_occupation.md`,
  `9787c61555d466c8384379df896b0bb8ee569412`, especially its exact
  Fourier contraction, actual-law construction and reserved damping.
* SCH, `trace_sparse_spectrum_holder_class.md`,
  `58f34d7791c9500987326f5bbebd7ad78efa8765`, for the original-
  classical realization and conditional occupation communication.
* SDH, `trace_sparse_fourier_holder_all_dimensions.md`,
  `431de202ffcac6bb349d1cbdbf1e1d2e47688bf0`, for the explicitly
  reconstructed dimension-independent communication interfaces.

Unlike BCS, the density estimate below does NOT use GFD or PTC.
It holds at every positive deterministic time, not just in occupation.

## FSD1. Class and conclusion

Fix d>=1, 0<sigma<2, a0>epsilon>0, and positive integers N,D.
For each coefficient allow N arbitrary fixed real vectors

    n_1,...,n_N in R^d.

No spacing, independence, nonzero condition, bound on their sizes,
or common lattice is required. They are fixed through the physical
time interval of that coefficient. Let Gamma_(t,w) be a jointly
measurable finite complex Fourier measure on R^d times R^d, with
variation at most epsilon, the reality symmetry, and increment
evenness as in BCS. Its spatial support must satisfy

    supp Gamma_(t,w) subset
       {(sum_(j=1)^N k_j n_j,m): k in Z^N,
                               |k|_1<=D, m in R^d}.    (FSD1.1)

Velocity Fourier measures, mark dependence and time dependence of
their weights and phases are arbitrary. Set

    k(t,x,v,w)=a0+int exp(i(n.x+m.v))Gamma_(t,w)(dn dm).

The actual law exists uniquely as in BCS2--3. From EVERY initial
phase probability, at each t>0, its literal real spatial marginal
has a bounded continuous density satisfying the explicit kinetic rate

    ||rho_t||_infinity<=C t^(-d(1+sigma)/sigma).        (FSD1.2)

The constant C depends only on d,sigma,a0,epsilon,N,D.
It is uniform in the generator vectors and all Fourier data.
There is no initial moment or spatial-density assumption.

With a supplied global extension agreeing almost everywhere with
the original PDE coefficient, exactly as in SCH1, this class has a
uniform classical Euclidean interior Holder estimate with constants
depending only on d,sigma,a0,epsilon,N,D. The vectors n_j may vary
arbitrarily between different equations. Their time independence
within each equation is part of FSD1.1.

## FSD2. The finite-generator word envelope

Put q=epsilon/a0, vartheta=(1-q)/2, qbar=2q/(1+q)<1.
For a dual word with r accepted shifts, each prefix spatial shift
has a representation sum k_j n_j with |k|_1<=Dr. Hence every
intermediate spatial frequency has modulus at least

    d_r(xi)=dist(xi,A_r),
    A_r={sum k_j n_j: |k|_1<=Dr}.                      (FSD2.1)

The set A_r is finite, even when the full additive group generated
by the n_j is dense. All repeated shifts and cancellations are
allowed. No uniqueness of the representation is needed.

Projecting free affine velocity frequencies onto their spatial
direction, as in SDH2, and summing free-flight lengths gives the
same reserved-damping estimate for t>=a:

    |f(t,xi,0)|<=sum_(r>=0) qbar^r
                   exp[-c_a d_r(xi)^sigma/(r+1)^sigma]. (FSD2.2)

Replace the distance exponential by the sum over ALL coefficient
vectors k with |k|_1<=Dr. Multiple representations only increase
this nonnegative upper bound. Tonelli and the square-root splitting
of qbar^r give

    |f(t,xi,0)|<=G_a(xi),
    G_a(xi)=C_a sum_(k in Z^N) r_D^|k|_1
         exp[-c_a'|xi-sum k_j n_j|^(sigma/(1+sigma))],
    r_D=qbar^(1/(2D))<1.                              (FSD2.3)

The inner geometric/residual sum is SSL4.1. There is no low-frequency
dilation remainder here: all rescaled n_j are simply allowed as new
generator vectors. This proof holds for arbitrary real output xi.

## FSD3. Integrability costs only finite additive rank

For an explicit time rate, one can integrate FSD2.2 BEFORE making
the stretched-exponential envelope. Its unabridged reserved exponent
is c_* t^(1+sigma)d_r(xi)^sigma/(r+1)^sigma, where c_*>0 is
structural. The finite set A_r has cardinality at most (2Dr+1)^N.
Replacing the distance exponential by the sum over its points gives

    int |f(t,xi,0)|dxi
      <=C_* t^(-d(1+sigma)/sigma)
           sum_(r>=0) qbar^r (2Dr+1)^N (r+1)^d.        (FSD3.0)

The series is finite because qbar<1. Every possible dependence or
irrational relation between generator vectors only reduces |A_r|.
This direct count proves the exact rate in FSD1.2.

Translation does not change the integral of the stretched exponential.
Therefore

    int_(R^d) G_a(xi)dxi
       <=C_a sum_(k in Z^N) r_D^|k|_1
       =C_a [(1+r_D)/(1-r_D)]^N<infinity.              (FSD3.1)

The integral bound is independent of every n_j, including arbitrarily
large or nearly dependent vectors. The initial characteristic was
bounded only by one in the word representation. Fourier inversion
of the ACTUAL probability characteristic thus gives a bounded
continuous density at each positive time, with

    ||rho_t||_infinity<=(2pi)^(-d)||f(t,.,0)||_L1,

proving FSD1.2. This does not require a density in full phase space.
It is compatible with singular velocity or full-phase marginals.

One should not infer a uniform spatial Fourier TAIL from FSD3.1:
the centers sum k_j n_j can escape to arbitrarily high frequencies
as the generator vectors vary. Nor does it supply a uniform spatial
Holder norm of the density. The uniform L-infinity density bound
itself is the stronger physical small-set estimate needed below.

## FSD4. The classical consequence and its exact limits

Kinetic/Galilean scaling and translation send the fixed generator
vectors to r^(1+sigma)n_j and rotate their complex phases. They
preserve N,D and the Fourier variation bound. Position reflection
and time reversal also preserve the class. Replacing small MARK
rows by a0 leaves FSD1.1 unchanged, as in SCH5.

Condition at any deterministic restart on any positive-probability
past event and normalize by a fixed kinetic scale. Its future is
an actual law of the same original coefficient class, from an
arbitrary initial probability. Thus FSD1.2 has the same constant
on the buffered normalized interval J_tau=[tau/2,tau]. In particular
its conditional spatial occupation density obeys

    rho(u,y)<=C_tau for almost every (u,y) in J_tau times R^d,
    int rho^2<=C_tau |J_tau|.                         (FSD4.1)

This property passes through each tagged path/control weak limit
by SCH3's convex lower-semicontinuity proof. Alternatively the
domination of occupation by C_tau du dy is directly weakly closed.
Its constants are independent of the probability of the past event.

Use the SUPPLIED global Fourier coefficient everywhere, cut only
small marks to a0, and apply the original-classical fixed-alpha
construction in SCH5. The finite-proposal phase density pays the
original PDE null sets. The original receiving tails, stopped
overshoots and source errors are exactly those in SCH5, not a
new unrestricted selector. The inner sharp-profile law inherits
FSD4.1. OLU then gives a spatially readable initial bit in an outer
alpha->0 actual-law limit, still retaining the same conditional
occupation bound. SCH4/SDH4's buffered spatial density-cylinder
communication contradicts this bit. This proves the stated proper-
class classical Holder conclusion in every dimension.

The result does not cover arbitrary spatial selectors. Even at one
mark, a bounded function can have infinite Fourier variation or
unbounded degree in every fixed finite generator list. A time-varying
spatial frequency n(t) need not belong to any one finite generated
set of bounded degree. BCS handles certain infinite sparse generator
families by an additional GFD argument; FSD does not silently treat
them as finite rank. The unrestricted target remains unresolved.
