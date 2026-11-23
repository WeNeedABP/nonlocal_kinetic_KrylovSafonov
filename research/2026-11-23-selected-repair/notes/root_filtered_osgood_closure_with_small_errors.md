# A filtered Osgood current would close at a logarithmic terminal age

Date: 23 November 2026. Author: `/root`.
Identifier: **FOC37**.
Status: **proved conditional closing criterion; the required complete
current remains unproved**. No new regularity regime is asserted.

## 1. Exact candidate and inputs

Use FBO37's nonnegative filtered Brier overlap on ONE actual common
source-feasible law, with one fixed terminal and the actual revealed
capped observer. The complete source is
`potential_filtered_brier_overlap_complete_current_and_endpoints.md`,
exact `166b2fe9a732d3364fcf53deaa3ccc0375588b5e`; its audit is
`ee5e61683cc9106571fe60f153240ece1652e315`. Its new actual finite-band
selector is constructed separately in FSL37,
`836c321104cd17a642b13a2b1773b20de99a2913`, audited at
`a9dc3842eee1e6ca0a8eb9264ef28cce6adf56ce`.

The filter is `g_i=(1-(f_i+u)/L)_+^2`, and the risk is

    F_H(t)=E_N int b_0 b_1/(b_0+b_1)dy,
    b_i=k_N*(g_i mu_t), tau=T-t.

The original cap height H tends to infinity through the native
contradiction stages. FIRST choose a sufficiently large finite L=L0,
depending only on the structural tuple and the entrance/source budget.
For all later H, the original requirements `u_0<L0<H/2` hold. FBO's
coarse loss O(1/L0) then gives a fixed positive entrance c0. No limiting
requirement forces L to be proportional to log H.

On the same candidate FBO proves the uniform fine bound

    0<F_H(t)<=C exp[-c_L tau^(-nu)], nu=1/sigma>0,       (O1)

where c_L>0 can be very small but is fixed after choosing L0. All
constants are uniform in the later native classical stage. The
fine estimate retains all actual posterior and covariance tails.

For context, the complete GOC35 physical Gaussian current and its audit,
`40c216a644e0b22bea13f30bffb996f9fdba6411` /
`ccf7d80e1ec1b5468e0ebabd0b19e6f96e0d2574`, were read in full.
They supply a same-prior PHYSICAL old-loss Osgood estimate. They do not
supply FBO's material/cross/copy balance. FOA37 separately shows that a
displayed old-loss Gaussian-score bound can be averaged without adding
an inverse-covariance logarithm. Neither statement proves the premise
in the next section.

## 2. The conditional complete-current premise

Choose M0 large enough that F_H+1<=M0/e on the range under consideration.
For some fixed beta in (0,1), put

    omega(x)=x[1+log(M0/x)]^beta, omega(0)=0.

It is increasing and concave on this range. Suppose the COMPLETE actual
current, including source completion, physical receiving products,
selected-row repair, and literal removed-copy adaptation, satisfies

    dF_H >= -A tau^(-1) omega(F_H)dt - dB_H,             (O2)

where A is finite and structural (it may depend on fixed L0), B_H is
nondecreasing, and on every truncated band tau>=epsilon,

    B_H(T-epsilon)-B_H(t0)
          <=C H^(-delta)(log H)^b epsilon^(-m),         (O3)

with delta>0, b real and m>=0 fixed. Ordinary absolute continuity or a
continuous BV formulation with the indicated measure inequality is
enough. Entrance time t0 is fixed with tau0=T-t0>0 and F_H(t0)>=c0.
The normalization B_H(t0)=0 is harmless.

This premise is explicitly missing. In particular O2 must not be
obtained by bounding only a favorable kernel component, dropping a
signed receiving product, or transferring another optimizer's law.

## 3. Exact lower bound with the full additive error

Fix a terminal band and put Z=F_H+B_H. Its maximum additive error
e_H is the right side of O3. For all sufficiently large H on the bands
chosen below, e_H<=1, so Z lies in the chosen monotonicity range.
Since F_H<=Z and omega is increasing, O2 implies

    dZ >= -A tau^(-1) omega(Z)dt.

Scalar comparison, or directly the chain rule while Z>0, gives

    Y(t)^(1-beta)
      <=Y(t0)^(1-beta)+(1-beta)A log(tau0/tau),
    Y=1+log(M0/Z).

Thus, for fixed structural constants C0,C1>0,

    F_H(t)>=M0 exp(1-[C0+C1 log(tau0/tau)]^(1/(1-beta)))
                                                        -e_H. (O4)

The same conclusion follows by smoothing the increasing error measure.
Adding its accumulated mass, rather than subtracting it from an
integrating factor without justification, is what keeps the sign in O4
correct. There is no signed first-zero issue for this positive risk.

## 4. A slowly approaching terminal face absorbs polynomial H errors

Take any fixed k>0 and the concrete age

    epsilon_H=(log H)^(-k).                             (O5)

Then O3 is at most `C H^(-delta)(log H)^(b+km)`. Write
p=1/(1-beta), a finite number. The positive term in O4 has size bounded
below by `exp[-C(1+log log H)^p]`. Consequently

    e_H / exp[-C(1+log log H)^p] ->0.                   (O6)

On the other hand O1 gives

    F_H(T-epsilon_H)<=C exp[-c_L(log H)^(k nu)],         (O7)

which is also negligible compared with that lower bound. Equations
O4, O6 and O7 contradict each other for sufficiently large H.

Therefore a complete Osgood current O2 with any fixed beta<1 and
the polynomial small error O3 would resolve the native contradiction.
For the Gaussian old-loss estimate the natural beta is sigma/2, so
this conditional consequence covers every 0<sigma<2. It is strictly
more flexible than requiring a linear relative clock. With NO additive
error, even a single fixed-L uniform limiting candidate contradicts
O1 by letting tau decrease to zero: a power of log(1/tau) cannot grow
as fast as tau^(-nu).

## 5. Exact scope and next obligation

At a polynomial age H^(-a), the Osgood lower bound can be smaller than
a polynomial H error. O5 is the useful change: it approaches the native
fine face slowly enough to preserve the small H error. It does not
alter the actual law, terminal, cap fields, or observer covariance.

The result has not proved O2. FBO's complete identity still contains
the localized feature/kernel receiving cross. Its nonnegative copy
adaptation does not allow the entire removed-copy contribution to be
discarded. A physical positive tail may be needed to pay that copy,
and a pointwise completion that consumes it cannot also use it a
second time. The next executable gate is a complete selected source
repair/current estimate in the Osgood class, with the same actual
filtered posterior throughout.
