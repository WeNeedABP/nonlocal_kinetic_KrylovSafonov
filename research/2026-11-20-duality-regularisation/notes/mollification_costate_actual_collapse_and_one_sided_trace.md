# Actual costate collapse and a one-sided reference trace

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **CAT34**.
Status: exact consequences for the attained finite GOC optimizers,
and a one-sided trace for CHR's weak costate limit. The missing
opposite trace is stated explicitly; no target closure is claimed.

Complete inputs read: GOC34
**b6a1c46483001788ec0759b01f75c2ca90599b78** with audit
**822b78a81b98c3f93c44e0a71ad6cd40956e35a6**; CHR34
**4adc29c90fbab037f825ed741000e789417ba582** with audit
**346e8f264f194562d30a38366afd9b816c6b54b7**; OHC34; and
the exact literal native source identity. This note does not use
any curvature budget from the old frozen-current optimizer.

## 1. The dual reward is small on its own actual population

Take an attained finite GOC optimizer. Let C_H bound its complete
stopped own-height occupation, including the frozen true exit
height, and let J be its actual observed overlap objective. Use
its scalar multiplier tau, first variations f_i, value v_i, and
gauge psi_i=v_i-tau chi F_i. Write

    g_i=f_i+tau chi A_i-tau F_i,
    E_small=J+tau(C_H+1)+o_stage(1).               (A1)

All quantities refer to THIS actual law. Euler's identity and
nonnegativity of f_i give

    sum_i E int_live f_i dt=J.

The original source A_i is absolutely bounded, and F_i>=0, so

    sum_i E int_live |g_i|dt<=C E_small.           (A2)

The stopped-height resource also contains its full after-exit
portion. Thus

    sum_i E[tau chi(tau_D)F_i(tau_D,Z_tau_D)
                              1_(tau_D<T_*)]<=tau C_H.    (A3)

No bounded surrogate is substituted for that receiving height.

Choose the finite original-row reference annulus so that its
pointwise source discrepancy on the source box is at most eta_j,
with eta_j->0 in the declared classical order. Following that
reference from ANY live starting point gives, since f_i>=0,

    v_i(t,z)>=-C tau eta_j.                       (A4)

This is a pointwise value comparison, not an occupation transfer.
The total initial optimal value is J-tau C_opt. Since stopped
Dynkin and F_i>=0 give C_opt>=-C_struct-o_stage, each individual
initial value is bounded above by C E_small, using A4 for the
other cohort and its fixed positive initial mass. The own initial
height tends to zero, so

    |psi_i(0,z_i)|<=C E_small.                    (A5)

## 2. Exact verification on the actual optimal history

The finite GOC value verifies the linear reward on its actual
optimal row. Equivalently its nonnegative Bellman slack has zero
total expectation on that law. The usual bounded finite-rate
verification, followed by the subcritical true-exit localization,
therefore gives at every deterministic time t

    p_i psi_i(0,z_i)
       =E[1_live psi_i(t,Z_t)]
         -E[tau chi(tau_D)F_i(tau_D,Z_tau_D)1_(tau_D<=t)]
         +E int_0^t 1_live g_i ds.                (A6)

This is the stopped gauge identity. The sign of its exit term is
negative. Equations A2--5 imply

    |E[1_live psi_i(t,Z_t)]|<=C E_small.           (A7)

Meanwhile A4 gives the pointwise lower bound

    psi_i>=-tau chi F_i-C tau eta_j.

Its actual time-integrated negative part is at most
C tau C_H+o_stage. Combining this with A7 yields

    sum_i int_0^T_* int |psi_i(t,z)|mu_i(t,dz)dt
                                             <=C E_small. (A8)

For CHR's fixed allowance and exponentially small fine observer,
J=O(alpha), tau=O(alpha), and C_H is structural. Hence the right
side is O(alpha). For SHM's newly growing allowance, the same
algebra gives O(alpha d_alpha), which still tends to zero but
does not give a uniform unnormalized height or phase-tail budget.

## 3. The constant baseline gives a one-sided pointwise trace

Suppose the CHR sequence has weak local costate limit a_i(t),
independent of phase, and the uniform sublinear growth established
there. Fix a compact set of starting phases and a compact time
interval strictly before T_*. For a small h>0, average its
baseline dynamic inequality over deterministic future lags
s in [h,2h]. The nonnegative positive-curvature source may be
dropped with its correct sign. The growth bound for g_i and the
baseline subcritical moments give

    psi_n(t,z)>= (1/h)int_h^(2h)
                   P_s^ell psi_n(t+s,z)ds
                              -C_K h-o_n(K,h).    (A9)

Here P_s^ell is the FREE additive baseline. Replacing the killed
path by the free one incurs only the displayed o_n: the source
boxes expand, and a slightly larger subcritical maximal moment
gives uniform integrability of the true exit and subsequent free
values. This step retains full receiving tails.

For fixed h, the averaged positive-age kernels form a compact
family in weighted L1 as the starting point ranges over the fixed
compact set. Thus local weak-star convergence and the uniform
tail bound pass the integral in A9 UNIFORMLY over those starts.
The limiting phase-independent average is

    a_(i,h)(t)=(1/h)int_h^(2h) a_i(t+s)ds.

Consequently

    liminf_n inf_(t,z in K)
           [psi_n(t,z)-a_(i,h)(t)]>=-C_K h.       (A10)

At right Lebesgue times, or using the BV right representative
identified in CHR, this gives the one-sided lower trace

    liminf_n psi_n(t,z)>=a_i(t+).                 (A11)

The uniform compact formulation A10 is the useful statement when
the starting sources vary with n. It does not give an upper trace.

## 4. What this implies, and what it still does not imply

For the FIXED-allowance CHR family, the actual occupation tails
are uniformly tight by F_i>=P, and each original cohort retains
its positive mass on every earlier horizon as the source box
expands. Integrate the positive part of A10 against those actual
measures. A8 sends the observed actual positive costate to zero.
For fixed compact radius first let n tend to infinity, then h
to zero; finally remove the phase tail using the uniform height
occupation. This proves

    a_i(t)<=0 for almost every earlier physical time.       (A12)

The initial own values also tend to zero by A5, consistently
giving a_i(0+)<=0 through A10. Its terminal trace is zero by CHR.

Nothing above excludes a negative phase-flat weak limit with
upward costate concentrations at the changing actual source
locations. A8 and weak Lebesgue convergence alone cannot make
those measures interchangeable. For the growing-allowance SHM
family, even the uniform phase tightness used in A12 must be
re-established if it is wanted; it is not inherited from its
diverging C_H.

The exact remaining comparison is an UPPER value/receiving trace
or a paid mechanism excluding those upward concentrations. UCO's
fixed-test union value and genuine finite operations are possible
tools, but their boundary/source prices must be proved. The
one-sided result here is not labelled a complete anchor transfer.
