# The remaining attenuated repair price is bounded by the actual gray mass

Date: 23 November 2026 UTC. Author: `/root`.
Identifier: **AGC37**.
Status: proved refinement of HDL37 on its unchanged actual law;
independent audit requested. Whole-copy and signed-gauge propagation
remain open.

## 1. Exact antecedents and retained price

Read HDL37, `repair_low_dual_price_and_gaussian_attenuation_localization.md`,
exact Git blob `5eec2f8cf018e87ac78391c4cce0be388cbdb92f`, in full;
also LGR37 `68b66e5173ba296d528dba77fa4dbf2a2f27c958`, with audit
`1fd41ee64c6c58e794e37e3ded763f8bd81f12b4`, and APR37 in this directory.

Use HDL's actual selected hinge law with Q>=4e Q_0>0 and write
S_Q=log(Q/(4Q_0))>=1, beta=sigma/2. Its only remaining adverse
repair price is

    D_att=Q_0 int_(B_low)mu(dz) pi(z)
                    int_(cheap,a_w<2Q_0/Q)|d_i(z,w)|nu(dw)/2.

Every restriction here is formed from the actual raw averaged
coefficient before selection. Keep the same actual prior, decision,
observer, low-dual source set and physical curvatures.

HDL proves on each retained mark

    pi|d_i| <=(4/L)|d_i| E_N int K_N P_i
                      1_(kappa^2|w|^2/2+|kappa w.xi|>S_Q)dy. (G1)

The stronger height dependence in G1 yields a gray-mass estimate
without identifying first-amplitude mass with risk.

## 2. Preserve the small sender height before integrating marks

At a source with pi>0, h_i<2L, the other cap equals H>4L, and

    a_i=(1-h_i/(2L))_+, P_i<=2a_i,
    G(h)=1-sum_j a_j^2=1-a_i^2.

On negative curvature d_i<0, nonnegativity of both receiving caps
gives |d_i|<=2f_i. Since f_i<=h_i and

    h_i a_i=2L a_i(1-a_i)<=L(1-a_i^2)=L G,

we obtain, pointwise in output and covariance,

    (4/L)|d_i|P_i <=(8/L)f_i P_i<=16G.               (G2)

At a zero-price source there is no retained debit. Therefore G2
can be inserted in G1 before dropping the source and mark
restrictions. This is a gray mass, independent of covariance and
output; no covariance monotonicity or independent posterior pair
has been assumed.

## 3. Integrate the actual Gaussian-mark tail

HDL's full stable tail calculation is

    int 1_(kappa^2|w|^2/2+|kappa w.xi|>S_Q)nu(dw)
       <=C kappa^sigma[S_Q^(-beta)+|xi|^sigma S_Q^(-sigma)]. (G3)

For each fixed source and covariance the score xi under K_N(y-z)dy
is a standard Gaussian, so its sigma moment is a fixed constant.
The actual RTO inverse-block moment gives E kappa^sigma<=C/tau.
Because S_Q>=1, S_Q^(-sigma)<=S_Q^(-beta). Combining G1--G3 yields

    D_att <=[C Q_0/(tau S_Q^beta)] Gbar,
    Gbar=int G(h(z))mu(dz).                          (G4)

The constant is independent of the cap height H and classical
stage at the declared fixed row and observer parameters. Formula
G4 uses the full original mark measure, not only a truncated core.
If Q_0=0, HDL has D_att=0 and this discussion is unnecessary.

On the positive set of a declared high gauge Fbar-R_hi Gbar>0,
the useful conditional consequence is

    D_att <=[C Q_0/(R_hi S_Q^beta)] Fbar/tau.          (G5)

This pays that restricted repair price with an ordinary positive-
risk clock. It does not turn that risk into the signed gauge.

## 4. A complete unchanged-law consequence with an explicit reserve

Add R(g-1) after selection, as in APR37, without changing the law.
The added exact source and Bregman are favorable. Combining HDL D23,
APR A1 and G4 gives

    (Fbar-R Gbar)'
       >=[a R/(R+4)]P_theta-E Copy_t F
          +int pi(delta J_i+eta)dmu
          +(R/L)int sum_i a_i(delta J_i+eta)dmu
          -[C Q_0/(tau S_Q^beta)]Gbar
          -(C Q/tau)omega(Fbar).                    (G6)

The favorable source pi(delta J_i+eta) in HDL refers to the actual
active cap at each source. The additional sum is over both caps.
All quantities are evaluated on the same law, and the entire joint
floor is spent only once on the displayed decision reserve. The
literal actual copy, including its adaptation, remains exactly once.

One may instead use the unspent joint floor formulation of HDL if
native receiving estimates require it. G6 and that alternative
allocation are not additional resources to be summed together.

G4 is a stronger localization than HDL's first-amplitude tail bound.
It isolates the remaining price in an actual source-only gray ledger.
The positive-risk Osgood clock, the copy, and the possibility of an
earlier zero of the signed gauge still require a complete native
history argument. No unrestricted regularity conclusion follows yet.
