# Velocity carriers force logarithmic and power losses in the full spatial occupation

Date: 2026-11-15 UTC.
Authors: `/root/independent_route` and `/root`.
Abbreviation: **LGC**, version 1.1.
Status: exact native lower construction, independently checked in
mathematical version 1 by audit `648dc4184364c80621abd9c8f92540b7d7311b19`.
The exact v1 blob `3f658826f863d0fd3bb5edf7e52697e017274103` is preserved
at `../versions/alternate_velocity_carrier_occupation_lower_v1.md`.
Version 1.1 adds only the SCH scope paragraph below and this provenance.
The two authors independently found the second-order
construction and the descending-subset extension during this run.
The parent's observation that negative epsilon removes every sign
cancellation upgrades the coefficient lower bounds to the actual law.

This is NOT a counterexample to the target Holder estimate. It shows
that DBI's full range s<1/2 for a first adjoint variation cannot remain
uniform for the complete law of the dense multifocal family. A weaker
positive spatial regularity exponent remains compatible with the result.

## 1. One actual full-stable family at a fixed structural tuple

Fix d=1, 0<sigma<2, a_0>0, and an amplitude 0<kappa<a_0. Normalize
the complete symmetric stable measure by

    int [1-cos(eta w)]nu_sigma(dw)=|eta|^sigma.

Work on T_x=R/(2pi Z) and unwrapped V in R with the literal transport
X'=V. Let N=5^L for arbitrarily large integers L, and choose once and
for all

    1/(1+sigma)<gamma<1.

Set

    k_N=N^(1/(1+sigma)),    a_N=N^(-sigma/(1+sigma)),
    j_min=ceil(gamma L),
    J=L-j_min,
    k_j=5^j,        j_min<=j<=L-1.

The mark bands are

    B_read={w:1/k_N<|w|<2/k_N},
    B_j={w:1/k_j<|w|<2/k_j}.                      (LGC1)

For sufficiently large L all these even bands are pairwise disjoint:
the velocity bands are separated by ratio 5, and k_j>=N^gamma is
larger than k_N by a factor tending to infinity. Define the ONE row

    q_N(t,x,v,w)=a_0-kappa [
         1_(B_read)(w)cos(Nx+(N-tN)v)
          +sum_(j=j_min)^(L-1)1_(B_j)(w)cos(k_j v)]. (LGC2)

It has fixed bounds a_0-kappa and a_0+kappa, independent of N. All
other marks retain the full stable baseline a_0. The spatial/velocity
phases are smooth; the mark dependence is measurable and even exactly
as allowed. For each finite N the marked union has finite intensity,
so stable noise with a finite even interlacing perturbation constructs
a genuine common-row Markov law. No tails, paths, or later exits are
removed. The row has both an outgoing phase and separate velocity
phases; it is not a single outgoing-coordinate row.

Use the SAME initial law for every N: X_0 is uniform on T_x and
independent of the full Cauchy velocity density

    r(v)=1/[pi(1+v^2)].

Its characteristic function is

    muhat_0(n,eta)=1_(n=0)exp(-|eta|)>=0.           (LGC3)

The initial velocity tails are retained completely. They are neither a
finite velocity grid nor a bounded receiver truncation.

Let Phi_N(t,n)=E exp(i n X_t) denote the actual spatial characteristic
function under LGC2. The result is that there are structural constants
c>0 and theta in (0,1), independent of N, such that

    int_(1/2)^1 |Phi_N(t,N)|^2 dt
                      >=c kappa^2 N^(-1+theta).   (LGC4)

The exact theta obtained below is small but strictly positive.

## 2. Exact all-order signs

Temporarily replace -kappa in LGC2 by a parameter epsilon and write
the actual characteristic expansion

    Phi_epsilon(t,n)=sum_(K>=0)epsilon^K R_K(t;n,0).

R_K is the Taylor coefficient, so the Kth derivative is K! R_K. For
each finite N, finite-rate perturbation gives the ordinary convergent
Duhamel expansion of the actual law. DWG's exact word formula can also
be used directly:
`alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md`,
blob `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.

Every mark symbol A_j(eta)=int_(B_j)(1-cos(eta w))nu_sigma(dw) is
nonnegative, and LGC3 makes the initial factor in EVERY word
nonnegative. Thus

    (-1)^K R_K(t;n,0)>=0                           (LGC5)

for all n,t. The baseline coefficient is zero at n=N because X_0 is
uniform. At epsilon=-kappa every nonzero Duhamel term is nonnegative:

    Phi_N(t,N)=sum_(K>=1)kappa^K |R_K(t;N,0)|.     (LGC6)

There is no cancellation hidden in the lower bounds that follow.
The uniform Fourier majorant |R_K|<=a_0^(-K), from summing the first
mark using sum_j A_j<=|eta|^sigma, also gives absolute convergence for
kappa<a_0. No limiting row or gluing is invoked.

## 3. A family of selected descending words

Let S be any subset of the J velocity indices, and put m=|S|. List
its indices in decreasing order j_1>...>j_m. The selected backward
word has K=m+1 interactions:

1. The read mode (N,N) with sign -1.
2. The velocity modes (0,k_(j_l)) with sign +1, in that descending order.

After the first interaction the spatial frequency is zero, and it stays
zero. The initial spatial factor in LGC3 therefore equals one.
Set

    K_S=sum_(j in S)k_j,
    T_S=1-K_S/N,
    I_S=[T_S-d_0/N,T_S],        d_0=1/10.          (LGC7)

The empty subset is allowed: then T_S=1 and I_S is one-sided within
the time interval. Since

    sum_(j=j_min)^(L-1)5^j < N/4,

every I_S lies in (1/2,1] for large N. Different subsets have different
base-5 sums, with separation at least k_(j_min). Therefore ALL 2^J
intervals I_S are pairwise disjoint.

For t in I_S define xi=N(t-T_S), so -d_0<=xi<=0. Immediately after
the read interaction, the velocity Fourier argument is

    N(t-1)=-K_S+xi.

Before writing the next largest k_j, it is minus the sum of the
remaining k's plus xi. That sum lies between k_j and (5/4)k_j.
Since k_j>=1, its magnitude is therefore between k_j and (3/2)k_j.
After all velocity writes, the initial velocity argument is exactly xi.
Its initial factor is exp(-|xi|)>=exp(-d_0).

## 4. Full mark rates times their true waiting intervals

In backward ages, restrict the first read age tau_1 and each following
gap Delta_l to the rectangle

    a_N<=tau_1<=2a_N,
    k_(j_l)^(-sigma)<=Delta_l<=2k_(j_l)^(-sigma).  (LGC8)

The change from ordered ages to (tau_1,Delta_1,...,Delta_m) has Jacobian
one. The total age is bounded by

    2a_N+2 k_(j_min)^(-sigma)/(1-5^(-sigma)),

which tends to zero uniformly in the subset S. For large N it is below
1/2, so the whole rectangle lies in the genuine time-ordered simplex
for every t in I_S.

Stable scaling gives constants c_read,c_write>0, depending only on
sigma and the fixed normalization, such that on this rectangle

    A_read(N tau_1)>=c_read k_N^sigma,
    A_j(eta_before_write)>=c_write k_j^sigma.      (LGC9)

For the read symbol, the rescaled argument N tau_1/k_N lies in [1,2].
For a write, |eta|/k_j lies in [1,3/2]. The integral of 1-cos(u z)
over 1<|z|<2 has a strictly positive minimum on both compact u ranges.
Thus these are exact complete-band lower bounds, not point-mark
approximations. The factors of k_N^sigma and k_j^sigma cancel their
waiting-interval lengths because k_N^sigma a_N=1.

The stable action before the read is at most

    N^sigma(2a_N)^(1+sigma)/(1+sigma)
                  =2^(1+sigma)/(1+sigma).

Each write waiting interval has action at most 2(3/2)^sigma. The
remaining initial free interval has action at most d_0^sigma, since its
velocity frequency is xi and its duration is at most one. Hence the
ENTIRE word action is bounded by C_0+C_1 m, with structural constants.

Including the exact factor 2^(-(m+1)) for the cosine choices and the
initial factor exp(-|xi|), integration over LGC8 yields constants
c_0,c_1>0, independent of N,m,S,t, with

    |R_(m+1)(t;N,0)|>=c_0 c_1^m,
                  t in I_S, |S|=m.              (LGC10)

Only one selected word was used. All other words of this same order
have the same sign by LGC5, so they cannot weaken the lower bound.
We may decrease c_1, if necessary, so that c_1<=1/(4a_0).

## 5. Logarithmic lower loss at order two, and the full-law power loss

For each m in {0,...,J}, the intervals for the binomial(J,m) subsets of
size m are disjoint and have length d_0/N. Therefore

    int_(1/2)^1 |R_(m+1)(t;N,0)|^2dt
       >=[d_0 c_0^2/N] c_1^(2m) binomial(J,m).    (LGC11)

In particular m=1 gives c J/N, which is at least c log(N)/N.
Thus a uniform constant/N dyadic estimate for the WEIGHTED second
coefficient is false. This does not contradict DWG7: that lemma
controls a fixed word's damping, whereas LGC11 sums different mark
prefixes with their actual weights.

For the actual row, LGC6 allows the selected m+1 term to be retained on
each I_S. Sum over ALL subsets, whose windows remain disjoint even when
their sizes differ. This gives

    int_(1/2)^1 |Phi_N(t,N)|^2dt
       >=[d_0 c_0^2 kappa^2/N]
                       sum_(m=0)^J binomial(J,m)(kappa c_1)^(2m)
       =[d_0 c_0^2 kappa^2/N]
                                  [1+(kappa c_1)^2]^J.       (LGC12)

Since J=L-ceil(gamma L)>=(1-gamma)L-1 and N=5^L, define

    theta=(1-gamma)log[1+(kappa c_1)^2]/log(5)>0.  (LGC13)

Our harmless cap c_1<=1/(4a_0), together with kappa<a_0, ensures
theta<1. Equation LGC12 then implies LGC4 with a structural constant.
All parameters determining the ellipticity tuple were fixed BEFORE
letting N grow.

## 6. Exact failure scope and the remaining upper-bound target

If the spatial marginal has an H_x^s density, its squared norm dominates
the contribution (1+N^2)^s |Phi_N(t,N)|^2; the same statement holds with
infinite norm if it does not. Hence

    int_(1/2)^1 ||Law(X_t)||_(H_x^s)^2dt
                            >=c kappa^2 N^(2s-1+theta).       (LGC14)

For any s>(1-theta)/2 this diverges along the constructed rows. In
particular there are s<1/2 for which no uniform full-law bound is
possible. The original first-order DBI range cannot be carried through
the whole series unchanged.

This lower result still permits a weaker positive spatial regularity
exponent, an L2 occupation bound, and the exact target's backward
classical Holder estimate. It supplies no two-nearby-state separation
by one bounded terminal payoff. Adjoint density concentration by itself
is not such a separation. The periodic-position/unwrapped-velocity
setting and globally linear transport also remain part of the statement.

The construction deliberately matches its velocity write frequencies
with their physical mark bands. DBI/DWG's GENERAL family has no such
matching restriction, and a general upper proof may not insert one.
The lower construction suggests factorial/logarithmic scale counting
at each fixed order and a contrast-dependent positive power loss after
summation. A uniform upper prefix estimate allowing arbitrary phase
shifts remains the next exact mathematical obligation.

**Stronger recovered scope: this constructed family is already
target-Holder closed.** Its spatial spectrum is only {0,+N,-N}.
In SCH take spatial base frequency kappa_sp=N and fixed balanced-digit
cost D=1, with any fixed sufficiently large admissible odd digit base.
At each mark, q_N-a_0 is one cosine, whose Fourier-measure total
variation is the fixed amplitude kappa<a_0. Velocity frequencies,
physical mark dependence, and the number of active bands are unrestricted
within that SCH budget. The exact source is
`../../2026-10-29-window/trace_sparse_spectrum_holder_class.md`, blob
`58f34d7791c9500987326f5bbebd7ad78efa8765`, with original-classical
realization audit `d9125a09b74b8338531952ed0978aafaba0ffe2d` and
communication audit `23c51bcc4a64854e03b41204d5d251620e8c8e66`.
SCH's constants are independent of kappa_sp=N and of these velocity
frequencies. Its complete scope was reopened in the recovery receipt
`alternate_recovered_sparse_fourier_class_scope_receipt.md`, blob
`4e98ac6583697589ba3ec3b466466f128e8263b2`.
Therefore LGC's full-law H_x^s range obstruction occurs INSIDE a family
where the exact classical target is proved. It does not contradict
SCH's spatial L2 occupation input: theta<1 and the lower bound here
excludes only the stated higher s range. Dense arbitrary spatial
prefixes in DBI/DWG remain a different, larger class.
