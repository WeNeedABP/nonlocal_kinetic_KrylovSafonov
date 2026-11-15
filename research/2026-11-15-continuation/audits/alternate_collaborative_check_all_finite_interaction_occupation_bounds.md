# Collaborative reconstruction of FIO v1

Date: 2026-11-15 UTC. Checker: `/root/independent_route`.

**Binding.** This check applies to
`notes/lag_all_finite_interaction_coefficients_have_uniform_spatial_occupation_bounds.md`,
Git blob `6331c39242d9ddd3b143cc7366762bc13d6bc410` (FIO v1).

**Verdict: NO GAP FOUND in the stated fixed-order theorem.** This is a
collaborative reconstruction, **not an independent audit**: I supplied
the bounded-prefix finite-clock envelope and contemporaneously checked
the large-prefix mass/density calculation during development. The
component recursion and assembled fixed-order application were derived
by `/root/lag_flux`. This receipt discloses that shared provenance rather
than treating the resulting agreement as independent evidence.

## 1. Exact scope checked

The checked setting is the actual finite perturbation of a full stable
row in DBI/DWG: periodic position, unwrapped velocity, globally linear
transport, pairwise disjoint even physical mark sets, and arbitrary
spatial and velocity phase frequencies. The initial signed phase measure
need only have finite total variation. The finite-intensity perturbation
justifies the Duhamel coefficients; no positive signed row is used.

For each fixed order K, the result is the dyadic estimate

    integral_[h,2h] sum_[N<=|n|<2N] |R_K(t;n,0)|^2 dt
       <= C_K M^2 (1+log N)^(K-1)/N.

R_K is the coefficient, not the derivative multiplied by K!. Constants
are uniform over the mark family and all frequency choices. No estimate
for the analytic sum at fixed nonzero amplitude is included. In
particular the conclusion does not contradict LGC's full-law loss of
part of the s<1/2 occupation range, nor establish the target theorem.

## 2. Common component budgets

I reconstructed the positive recursion FIO2 from the DWG output-symbol
orientation. Once a prefix (S,Z) is fixed, its affine frequency

    eta(u)=u(n+S)+Z-tS

is independent of the preceding arrival age. Thus the literal arrival
density, including all preceding damping but excluding the following
free interval, satisfies FIO2.

The first-generation scale L_N=N^[-sigma/(1+sigma)] gives one common
mass and density bound for every n in the dyadic block and every t:
the rescaling a=L_N u leaves an integrable, bounded envelope times
beta_j(N^[1/(1+sigma)])/L_N. Summation over the disjoint physical marks
therefore gives FIO4 without a separate supremum over parameters.

For bounded |S| and for a distant |Z|, the ranges of both the
instantaneous radius and the incoming effective radius lie in the
claimed common interval. The finite affine-clock estimate bounds the
outgoing mass after integration against the incoming density. The
endpoint row estimate, together with its finite-time bound, bounds the
outgoing density by the same E_j envelope. Consequently the budget
e_j is chosen once for all n,t, before summing children. The dyadic
physical-shell proof of FIO6 retains the disjoint shell fractions before
the supremum; both small- and large-physical-mark tails are summable.

For |S|>4N and |Z|<=C_*|S|, I checked both independent mass bounds on
an outgoing radius shell R:

    mass <= C B beta_j(R),
    mass <= C B beta_j(R) R/(|S| ell).

The second follows from the row-density bound and the age length of the
intersection of an affine line of speed |n+S| with a ball of radius 2R.
The indicator of that shell may depend on n,t; its *budget* does not.
With m_R=min(1,R/(|S|ell)), the assignments

    B_child=C B beta_j(R)m_R,  ell_child=ell m_R

simultaneously bound the mass and the density. The zero-radius set
contributes zero. All positive small shells are retained through Tonelli;
there is no omitted concentration remainder.

The large shells retain width ell and number O(1+log(T_*/ell)). The
small shells have masses decreasing geometrically while their log widths
increase linearly. This proves FIO9 with the displayed finite D_m. The
same positive component decomposition can be used for every moment m;
only the subsequent numerical bound depends on m. Concatenating it
across literal prefixes therefore gives FIO12 without a hidden choice
of parameter-dependent branch constants.

## 3. Long interval, suffix, and lattice/time order

On the simplex piece indexed by j, the selected free interval has length
at least h/(K+1). Affine norm equivalence controls both its slope n+S_j
and its intercept Z_j-tS_j, uniformly over the interval's possible
location in [0,2h]. This is the age-independent FIO13.

The correct order is essential and is followed in FIO:

1. Bound the square of each partial coefficient using the exact
   positive row mass Z_K^j<=a_0^(-K).
2. Split the actual damping into two equal factors and extract the
   age-independent localization on that simplex piece.
3. Drop the simplex-piece restriction only after that extraction.
4. Sum the older suffix, conditional on the prefix and its arrival age,
   with the exact DWG row bound at c=a_0/2.
5. Integrate the remaining prefix arrival density using its already
   common component mass B_alpha.

The extracted localization depends on the fixed prefix S_alpha,Z_alpha
but not on its arrival age, so the last step is legitimate even for
parameter-dependent shell components. No product of an unweighted
wordwise localization bound and an unrelated summed row bound is made.

Finally, if |S|>=N/2, integration in t of
exp(-c|Z-tS|^sigma) supplies C/N, and the translated lattice sum is
bounded. If |S|<N/2, then |n+S|>=N/2; half its exponential absorbs N
and half bounds the lattice sum. The constants depend on K through the
long-interval coercivity, but not on a prefix. Summing the component
budgets is consequently allowed. The j=0 piece has baseline exponential
decay in n. At n=0, all positive-order coefficients vanish at the first
mark symbol. These facts also justify the stated fixed-order Sobolev
conclusion.

## 4. Quantitative limitation retained

The explicit displayed recursion C_m=C_*[1+D_m], followed by a product
over m, is finite and sufficient for every fixed K. Since D_m grows on
a factorial scale, this particular bound grows much faster than a
geometric sequence. FIO does not claim otherwise. The pointwise exact
row bound and the coefficient-amplitude reserve cannot simply be
multiplied into the common prefix estimate to sum the orders.

It may be possible to sharpen the constants by retaining the complete
positive log-width transition rather than separately bounding each
moment by D_m u^m. That is a possible refinement, not an input to this
check and not an amplitude-sum conclusion.

## Exact inputs reopened or reconstructed

- DWG v1: `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.
- KSU v1: `195cf3402445997e8c26f92b6d8e652b7490c0a1`; my separate
  independent audit is `5424bfde9c10167d94787f7618d15d49d7faa3ee`.
- FAE v1: `053c8ec9e3b01c190e8323e4d9f6542190c42ebe`.

The global linear-transport scope is retained; this check makes no
automatic transfer to the different periodic-velocity transport in PCE.
